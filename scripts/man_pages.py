# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""What the manual pages say that the parsers do not know.

``scripts/gen_cli_docs.py`` puts this beside the options and commands it
reads from each program's own parser. Every example here has been run.
"""

from __future__ import annotations

from dataclasses import dataclass

Terms = tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class Page:
    """The hand-written part of one program's manual page."""

    program: str
    summary: str
    parser: str
    description: tuple[str, ...]
    exit_status: Terms
    examples: Terms
    see_also: tuple[str, ...]
    environment: Terms = ()
    files: Terms = ()


REPOSITORY = "https://github.com/sebastienrousseau/bankstatementparser-lsp"

PAGES = (
    Page(
        program="bankstatementparser-lsp",
        summary="language server for MT940 bank statements",
        parser="bankstatementparser_lsp._cli:build_parser",
        description=(
            "bankstatementparser-lsp is a Language Server Protocol server. "
            "An editor starts it and speaks to it on the standard input and "
            "output; nobody types to it by hand. While somebody edits an "
            "MT940 bank statement, it marks missing tags and lines that "
            "are not well formed.",
            "It uses no network. It ends when the editor closes the "
            "connection.",
        ),
        exit_status=(
            ("0", "The server ended, or printed its help or version."),
            ("2", "The options are wrong."),
        ),
        examples=(
            (
                "Start the server from Neovim 0.11 or later:",
                'vim.filetype.add({ extension = { mt940 = "mt940" } })\n'
                'vim.lsp.config["mt940"] = {\n'
                '  cmd = { "bankstatementparser-lsp" },\n'
                '  filetypes = { "mt940" },\n'
                "}\n"
                'vim.lsp.enable("mt940")',
            ),
            (
                "Check which version is installed:",
                "bankstatementparser-lsp --version",
            ),
        ),
        see_also=(
            "The core library and its command: bankstatementparser(1)",
            "https://github.com/sebastienrousseau/bankstatementparser-lsp",
        ),
    ),
)
