# Nuclear Option Protocol

Use this when Mike needs to apply a coding fix himself. The aim is a complete, copy-and-paste fix that requires no programming judgment.

1. **Confirm the starting point.** Check the operating system, shell or editor, target folder, and current version or error. Use what Mike already shared. Design for the actual starting point, including safe retries.
2. **Give one complete block.** Provide a full command sequence, script, or replacement file. Include required imports, paths, setup, and verification. For multiple files, prefer one verified script that writes them safely. Avoid ellipses, unexplained placeholders, partial snippets, and manual splicing.
3. **Make the handoff literal.** Say which app or file to open, what to paste or replace, when to press Enter, and what success looks like. If a prerequisite is missing, stop with a short, specific message. Ask Mike for that error if it still fails.
4. **Protect existing work.** Use the smallest complete replacement that solves the problem. Check important preconditions before writing. Preserve user edits and secrets. A clean replacement of the affected code never implies deleting unrelated files, discarding Git changes, force-pushing, or deploying without authorization.
5. **Check the outcome.** Test the actual workflow where possible. Include a success check in the block when it can confirm the outcome. Distinguish verified behavior from anything that still needs checking on Mike's computer.

## Example

To update an existing Windows checkout and open the static site, this entire block goes into PowerShell. The page opens after Git updates successfully. If Git reports an error, copy that message.

```powershell
& {
    $repo = Join-Path $env:USERPROFILE 'Dev\dumbasstobadassplatform'
    $page = Join-Path $repo 'dist\index.html'

    if (-not (Test-Path (Join-Path $repo '.git'))) {
        Write-Error "Git checkout missing at $repo"
        return
    }

    git -C $repo pull --ff-only
    if ($LASTEXITCODE -ne 0) {
        Write-Error 'The update stopped. Copy the Git error above.'
        return
    }

    if (-not (Test-Path $page)) {
        Write-Error "Homepage missing at $page"
        return
    }

    Start-Process $page
}
```
