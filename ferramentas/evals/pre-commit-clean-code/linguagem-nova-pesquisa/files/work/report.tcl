# procedure that writes the summary
proc write_summary {path rows} {
    # open the file
    set handle [open $path w]
    foreach row $rows {
        lassign $row name area slack
        ##nagelfar ignore Unknown variable
        puts $handle [format $::row_format $name $area $slack]
    }
    # close the file
    close $handle
}
