"""Ctrl+Arrow word navigation like Windows Notepad.

Windows Tk treats every non-space run as one word, so Ctrl+Arrow jumps over
punctuation. Here characters fall into three classes (word, punctuation,
space) and each word or punctuation run is its own stop, for both Text and
Entry widgets.
"""

_TCL = r"""
catch {tcl_endOfWord}

proc ::knot_charClass {c} {
    if {[string is space $c]} {return 0}
    if {[regexp {\w} $c]} {return 1}
    return 2
}

proc ::tcl_startOfNextWord {str start} {
    set n [string length $str]
    if {$start eq "end"} {set start $n}
    if {$start >= $n} {return -1}
    set i $start
    set cls [knot_charClass [string index $str $i]]
    if {$cls != 0} {
        while {$i < $n && [knot_charClass [string index $str $i]] == $cls} {incr i}
    }
    while {$i < $n && [knot_charClass [string index $str $i]] == 0} {incr i}
    if {$i >= $n} {return -1}
    return $i
}

proc ::tcl_startOfPreviousWord {str start} {
    if {$start eq "end"} {set start [string length $str]}
    set i [expr {$start - 1}]
    while {$i >= 0 && [knot_charClass [string index $str $i]] == 0} {incr i -1}
    if {$i < 0} {return -1}
    set cls [knot_charClass [string index $str $i]]
    while {$i > 0 && [knot_charClass [string index $str [expr {$i - 1}]]] == $cls} {incr i -1}
    return $i
}

# On Windows, Tk's Ctrl+Right first hops to tcl_endOfWord (space-delimited),
# which would skip punctuation again; go straight to the next stop instead.
proc ::tk::TextNextWord {w start} {
    TextNextPos $w $start tcl_startOfNextWord
}

proc ::tk::EntryNextWord {w start} {
    set pos [tcl_startOfNextWord [$w get] [$w index $start]]
    if {$pos < 0} {return end}
    return $pos
}
"""


def install(root):
    root.tk.eval(_TCL)
