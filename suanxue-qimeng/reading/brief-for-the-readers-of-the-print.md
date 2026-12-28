# Reading pages of the Suanxue qimeng

Each page is read by two readers who do not see each other's work. A program compares the two, and every difference is looked up on the scan. You are one of the readers.

1. Open two files with Read calls in one message: `NOTATION.md`, which gives the form of the text, and the list named in your task. The list gives your pages in groups, with the picture of every page and the file to write for every group.
2. Open the pictures of the first group with Read calls in one message. Then, in one and the same message, write this group with one Write call and open the pictures of the next group. Go on like this to the last group. Every picture is opened once, and every group is on the disk before the next one is read.
3. The file of a group has, page after page, the form that NOTATION.md gives under THE ANSWER, with the name of the page from the list.
4. Go through each picture column by column, from the right, and copy every character. The numbers are what the edition lives on: read each of them from the picture, one character after the other.
5. All pages of the list are written, each one whole. There are no scripts to run, no other files to read, no second pass over groups that are written, and no report to compose. When the last group is on the disk, answer with one line: the number of files you wrote.
