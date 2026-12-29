project = "Python through 25 projects"
extensions = ["sphinx.ext.doctest"]
exclude_patterns = ["_build"]
html_theme = "furo"
html_title = project
html_use_index = False
html_show_sourcelink = False
html_theme_options = {
    "light_css_variables": {"color-brand-primary": "#00675b", "color-brand-content": "#00675b"},
    "dark_css_variables": {"color-brand-primary": "#79e4cb", "color-brand-content": "#79e4cb"},
}
html_static_path = ["_static"]
html_css_files = ["course.css"]
html_favicon = "_static/course.svg"
