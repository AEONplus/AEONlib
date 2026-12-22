project = "AEONlib"
html_theme = "furo"
extensions = [
    "myst_parser",
    "sphinx.ext.apidoc",
    "sphinx.ext.napoleon",
    "sphinxcontrib.autodoc_pydantic",
]

apidoc_modules = [
    {"path": "../src/aeonlib", "destination": "_generated", "separate_modules": True},
]

# autodoc_pydantic registers class-based documenters.
autodoc_use_legacy_class_based = True
autodoc_default_options = {
    "ignore-module-all": True,
    "exclude-members": "settings",
}
autodoc_member_order = "bysource"
autodoc_preserve_defaults = True
autodoc_pydantic_model_show_json = False
autodoc_pydantic_settings_show_json = False
# TODO: Fix instrument generator to use Field() instead of Annotated with arbitrary metadata.
autodoc_pydantic_field_show_constraints = False
