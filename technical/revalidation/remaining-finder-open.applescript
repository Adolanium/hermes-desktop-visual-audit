on run argv
  set folderpath to item 1 of argv
  tell application "Finder"
    set w to make new Finder window to (POSIX file folderpath as alias)
    set current view of w to list view
    set bounds of w to {1490, 115, 1915, 590}
    set toolbar visible of w to false
    set sidebar width of w to 0
    activate
    return id of w
  end tell
end run
