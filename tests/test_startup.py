import os
import tkinter as tk

import pytest


@pytest.fixture
def app(monkeypatch, tmp_path):
    if os.name != 'nt' and not os.environ.get('DISPLAY'):
        pytest.skip('A display is required; use xvfb-run for Linux GUI tests')

    import EgonTE
    from services.config_service import ConfigService

    assert EgonTE.req_lib, str(EgonTE.missing_dependency_error)
    monkeypatch.chdir(os.path.dirname(EgonTE.__file__))
    monkeypatch.setattr(ConfigService, 'SETTINGS_FILE', str(tmp_path / 'settings.json'))
    monkeypatch.setattr(EgonTE.Window, 'load_links', lambda self: None)
    monkeypatch.setattr(EgonTE.Window, 'opening_msg', lambda self, insert_lf: None)
    monkeypatch.setattr(EgonTE.Window, 'check_version', lambda self: None)
    errors = []
    monkeypatch.setattr(EgonTE.Window, 'report_callback_exception', lambda self, *error: errors.append(error))
    window = EgonTE.Window()
    try:
        window.update()
        yield window
        window.update()
        assert not errors, errors
    finally:
        window.destroy()


def test_editor_can_save_reopen_and_change_theme(app, monkeypatch, tmp_path):
    from services import file_service

    content = 'Python 3.14 — שלום\nSaved from EgonTE.'
    target = tmp_path / 'document.txt'
    app.EgonTE.delete('1.0', tk.END)
    app.EgonTE.insert('1.0', content)
    monkeypatch.setattr(file_service.filedialog, 'asksaveasfilename', lambda **kwargs: str(target))
    assert app.save_as() == str(target)
    assert target.read_text(encoding='utf-8') == content

    app.EgonTE.delete('1.0', tk.END)
    app.file_name = ''
    monkeypatch.setattr(file_service.filedialog, 'askopenfilename', lambda **kwargs: str(target))
    app.open_file()
    assert app.EgonTE.get('1.0', 'end-1c') == content
    app.EgonTE.insert(tk.END, '\nEdited again.')
    assert app.save()
    assert target.read_text(encoding='utf-8') == content + '\nEdited again.'

    for enabled in (True, False):
        app.night_mode.set(enabled)
        app.night()
        app.update()
    assert app.dynamic_overall == app.default_background
    assert app.font_family.get()
    assert not app.check_ver_v.get()


def test_popups_open_without_windows_dependencies(app):
    from pop_ups.file_template_generator_popup import open_document_template_generator
    from pop_ups.knowledge_popup import open_knowledge_popup

    app.find_replace()
    open_knowledge_popup(app, 'dict')
    open_document_template_generator(app)
    app.update()
    assert len([child for child in app.winfo_children() if isinstance(child, tk.Toplevel)]) >= 3


def test_docform_renders_and_blocks_unsafe_template(tmp_path):
    pytest.importorskip('docform')
    from docx import Document
    from jinja2.exceptions import SecurityError

    from services.document_template_service import render_document_template

    source = tmp_path / 'template.docx'
    output = tmp_path / 'output.docx'
    document = Document()
    document.add_paragraph('Hello {{ name }}')
    document.save(source)
    render_document_template(source, output, {'name': 'EgonTE'})
    assert Document(output).paragraphs[0].text == 'Hello EgonTE'

    document = Document()
    document.add_paragraph('{{ cycler.__init__.__globals__.os.name }}')
    document.save(source)
    with pytest.raises(SecurityError):
        render_document_template(source, output, {})
