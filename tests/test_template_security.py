from pathlib import Path

import pytest

from services import document_template_service as service


def test_unreviewed_docform_is_rejected_before_import(monkeypatch, tmp_path):
    monkeypatch.setattr(service, 'version', lambda name: '99.0.0')
    with pytest.raises(RuntimeError, match='has not been approved'):
        service.render_document_template('unused.docx', tmp_path / 'output.docx', {})
    assert not (tmp_path / 'output.docx').exists()


def test_old_jinja_is_rejected(monkeypatch, tmp_path):
    monkeypatch.setattr(service, 'version', lambda name: '1.0.2' if name == 'docform' else '3.1.5')
    with pytest.raises(RuntimeError, match='Update Jinja2'):
        service.render_document_template('unused.docx', tmp_path / 'output.docx', {})


def test_application_objects_are_rejected(monkeypatch, tmp_path):
    monkeypatch.setattr(service, 'version', lambda name: '1.0.2' if name == 'docform' else '3.1.6')
    with pytest.raises(ValueError, match='JSON-compatible'):
        service.render_document_template('unused.docx', tmp_path / 'output.docx', {'callback': lambda: None})


def test_values_are_escaped_and_templates_cannot_mutate_context(tmp_path):
    pytest.importorskip('docform')
    from docx import Document
    from jinja2.exceptions import SecurityError

    source = tmp_path / 'template.docx'
    output = tmp_path / 'output.docx'
    document = Document()
    document.add_paragraph('{{ value }}')
    document.save(source)
    service.render_document_template(source, output, {'value': '<hello> & goodbye'})
    assert Document(output).paragraphs[0].text == '<hello> & goodbye'

    document = Document()
    document.add_paragraph('{{ values.clear() }}')
    document.save(source)
    with pytest.raises(SecurityError):
        service.render_document_template(source, tmp_path / 'blocked.docx', {'values': [1, 2]})
    assert not (tmp_path / 'blocked.docx').exists()


def test_installer_includes_current_platform_requirements():
    from packaging.requirements import Requirement

    from dependencies.large_variables import (
        library_list,
        library_optional,
        library_pins,
    )

    root = Path(__file__).resolve().parents[1]
    for filename, packages in (('requirements.txt', library_list), ('requirements-optional.txt', library_optional)):
        expected = set()
        for line in (root / filename).read_text().splitlines():
            if not line.strip() or line.startswith('#'):
                continue
            requirement = Requirement(line)
            if not requirement.marker or requirement.marker.evaluate():
                expected.add(requirement.name.lower().replace('_', '-'))
        actual = {Requirement(item).name.lower().replace('_', '-') for item in packages}
        assert actual == expected
    assert library_pins['docform'] == 'docform==1.0.2'
    assert library_pins['jinja2'] == 'jinja2>=3.1.6'
