\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{misp-book-slides}[MISP Book training slides]

\PassOptionsToClass{aspectratio=169}{beamer}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{beamer}}
\ProcessOptions\relax
\LoadClass{beamer}
