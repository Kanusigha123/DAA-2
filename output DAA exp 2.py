Python 3.12.0 (tags/v3.12.0:0fb18b0, Oct  2 2023, 13:03:39) [MSC v.1935 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> 
========================= RESTART: C:/Kanu/DAA exp 2.py ========================
Text: AABAACAADAABAABA
Pattern: AABA

Naive -> Matches at: [0, 9, 12], Comparisons: 30
KMP   -> Matches at: [0, 9, 12], Comparisons: 18
RK    -> Matches at: [0, 9, 12], Comparisons: 12

     Pattern      Naive        KMP         RK
--------------------------------------------------
          AB      12506      10000       1250
        ABCD      13281      10000        242
      ABCDAB      13325      10009        144
    ABCDABCD      13325      10009        127
>>> 
========================= RESTART: C:/Kanu/DAA exp 2.py ========================
Text: AABAACAADAABAABA
Pattern: AABA

Naive -> Matches at: [0, 9, 12], Comparisons: 30
KMP   -> Matches at: [0, 9, 12], Comparisons: 18
RK    -> Matches at: [0, 9, 12], Comparisons: 12

     Pattern      Naive        KMP         RK
--------------------------------------------------
          AB      12476      10000       1202
        ABCD      13250      10000        255
      ABCDAB      13303      10008        146
    ABCDABCD      13303      10009        141
