'''Render custom Word templates with reviewed dependencies and safe defaults.'''

import json
from importlib.metadata import PackageNotFoundError, version

APPROVED_DOCFORM_VERSION = '1.0.2'


def render_document_template(template_path, output_path, context):
    # Check metadata before importing the optional rendering library.
    try:
        docform_version = version('docform')
        jinja_version = version('jinja2')
    except PackageNotFoundError as error:
        raise RuntimeError(
            'Custom Word templates need docform==1.0.2 and Jinja2>=3.1.6. '
            'See the verified installation steps in README.md.'
        ) from error
    if docform_version != APPROVED_DOCFORM_VERSION:
        raise RuntimeError(
            f'docform {docform_version} has not been approved for this editor. '
            f'Install docform=={APPROVED_DOCFORM_VERSION}.'
        )

    from packaging.version import Version

    if Version(jinja_version) < Version('3.1.6'):
        raise RuntimeError('Update Jinja2 to version 3.1.6 or newer before rendering templates.')

    # Do not expose application objects, callbacks or file handles to templates.
    try:
        plain_context = json.loads(json.dumps(context, allow_nan=False))
    except (TypeError, ValueError) as error:
        raise ValueError('Template values must contain only JSON-compatible data.') from error

    from docform import DocxTemplate
    from jinja2.sandbox import ImmutableSandboxedEnvironment

    environment = ImmutableSandboxedEnvironment(autoescape=True)
    document = DocxTemplate(str(template_path))
    document.render(plain_context, jinja_env=environment, autoescape=True)
    document.save(str(output_path))
    return str(output_path)
