# Ellenote examples

[Ellenote](https://ellenote.app/) is a Markdown editor for Windows and macOS from Phoentx Pty Ltd. This example uses ordinary Markdown files. It contains no application source code or installer.

## Try a change in three minutes

1. Download the repository as a ZIP and extract it. Open the notes folder in Ellenote or another Markdown editor.
2. Open [Proposal.md](notes/Proposal.md). Follow the relative link to [Schedule.md](notes/Schedule.md). The link leads to the file. It does not print the deadline in the proposal.
3. In Ellenote, use the section embed feature to place the Delivery section of Schedule.md under Delivery in Proposal.md. The sample deliberately starts with a portable link so you can compare the two behaviors.
4. Check the proposal for 12 May. If you have export enabled, export a PDF named Proposal-sent-01.pdf outside the notes folder. Open it and check the date.
5. In Schedule.md change 12 May to 14 May and save. Check the proposal again. Its embedded section should now say 14 May. The old PDF should still say 12 May.

## Check the handoff

Open [Handoff.md](notes/Handoff.md) before sending files. To compare the current Markdown source with the last copy you exported, run the following from the repository root. Python 3.9 or later is sufficient.

    python3 snapshot.py record
    python3 snapshot.py check

Record only after checking the export. The script writes snapshot.json locally. It reads Markdown files and never modifies them. It cannot inspect your PDF or determine whether an edit affects a specific export.

Editing and saving remain free after the 15-day trial. Export requires a personal license after the trial. See [pricing](https://ellenote.app/#buy) and the [PDF guide](https://ellenote.app/blog/can-you-edit-markdown-after-exporting-to-pdf).

## Further reading

- [How to revise a long document without losing the version you sent](https://medium.com/@michelle.mo_95078/how-to-revise-a-long-document-without-losing-the-version-you-sent-5d95baae1782)
- [Which Markdown files changed after you exported that PDF?](https://dev.to/michelle_7/which-markdown-files-changed-after-you-exported-that-pdf-4487)
