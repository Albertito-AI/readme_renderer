"""Explain CLI format choices without loading a file, package or renderer."""

import re
from pathlib import PurePosixPath

DESCRIPTION = (
    "Compare readme_renderer CLI format inference for a README file and "
    "package metadata. Omit content_type when Description-Content-Type is absent. "
    "Optionally scan a supplied excerpt for disabled reStructuredText directives."
)
SCHEMA = {
    "type": "object", "required": ["filename"], "additionalProperties": False,
    "properties": {
        "filename": {"type": "string", "minLength": 1, "maxLength": 256},
        "content_type": {"type": "string", "maxLength": 200},
        "excerpt": {"type": "string", "maxLength": 12000},
    },
}
EXAMPLE = {"filename": "README.md", "excerpt": "# Package overview"}
FORMATS = {"text/x-rst": "rst", "text/markdown": "md", "text/plain": "txt"}
DIRECTIVE = re.compile(r"^\s*\.\.\s+(raw|include)::", re.IGNORECASE)


def analyse(data: dict) -> dict:
    # __main__.py compares the whole header and infers rst when absent.
    suffix = PurePosixPath(data["filename"]).suffix.lstrip(".")
    file_format = suffix if suffix in FORMATS.values() else None
    package_format = FORMATS.get(data.get("content_type", "text/x-rst"))
    review = []
    if not file_format:
        review.append("Use a lower-case .md, .rst or .txt suffix or specify --format.")
    if not package_format:
        review.append("The CLI does not recognise this exact header. "
                      "Check metadata and supply --format for local tests.")
    elif file_format and file_format != package_format:
        review.append("File and package select different renderers. "
                      "Confirm the intended syntax and the built distribution's metadata.")
    candidates = []
    if "rst" in (file_format, package_format):
        for index, line in enumerate(data.get("excerpt", "").splitlines(), 1):
            match = DIRECTIVE.match(line)
            if match:
                candidates.append(index)
        if candidates:
            review.append("Review possible raw or include directives. "
                          "These are disabled for RST. Literal examples may also match.")
    return {
        "file_format": file_format, "package_format": package_format,
        "package_default_used": "content_type" not in data,
        "possible_directive_count": len(candidates), "first_directive_lines": candidates[:20],
        "review": review,
        "scope": "CLI inference only. Confirm the built distribution with twine check.",
    }
