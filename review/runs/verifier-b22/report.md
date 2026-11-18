A: 133 judged, 1 missed entries, verdicts {'correct': 104, 'wrong': 15, 'unclear': 14}
B: 133 judged, 2 missed entries, verdicts {'correct': 113, 'unclear': 9, 'wrong': 11}
C: 133 judged, 1 missed entries, verdicts {'correct': 106, 'wrong': 20, 'unclear': 7}
M: 133 judged, 2 missed entries, verdicts {'correct': 107, 'wrong': 22, 'unclear': 4}

## 1. Repeat agreement
Lines judged by all three: 133 (A-only/B-only/C-only sets: A:[], B:[], C:[])
All three same verdict: 99/133 = 0.744
A-B: n=133 agreement 0.782, kappa 0.317
A-C: n=133 agreement 0.910, kappa 0.745
B-C: n=133 agreement 0.782, kappa 0.289
Lines any run called wrong: 27; called wrong by 1/2/3 runs: 10/15/2
  2692: A=wrong/support B=unclear/None C=wrong/use
  2704: A=wrong/support B=correct/None C=wrong/support
  2706: A=wrong/support B=correct/None C=wrong/support
  2707: A=unclear/None B=wrong/placement C=unclear/None
  2712: A=wrong/use B=unclear/None C=wrong/use
  2713: A=wrong/support B=correct/None C=wrong/support
  2719: A=wrong/support B=correct/None C=wrong/support
  2722: A=unclear/None B=correct/None C=wrong/support
  2729: A=unclear/None B=wrong/placement C=wrong/placement
  2730: A=correct/None B=wrong/support C=correct/None
  2734: A=correct/None B=wrong/placement C=correct/None
  2742: A=correct/None B=wrong/support C=correct/None
  2746: A=wrong/placement B=wrong/placement C=unclear/None
  2749: A=wrong/support B=correct/None C=wrong/support
  2750: A=correct/None B=wrong/support C=correct/None
  2760: A=wrong/support B=correct/None C=wrong/support
  2761: A=correct/None B=correct/None C=wrong/use
  2769: A=wrong/support B=correct/None C=wrong/support
  2770: A=wrong/support B=correct/None C=wrong/support
  2772: A=wrong/use B=wrong/use C=wrong/use
  2780: A=wrong/support B=wrong/support C=wrong/support
  2786: A=correct/None B=wrong/support C=correct/None
  2801: A=wrong/placement B=unclear/None C=wrong/placement
  2809: A=wrong/support B=correct/None C=wrong/support
  2812: A=unclear/None B=wrong/use C=wrong/use
  2814: A=unclear/None B=correct/None C=wrong/support
  2820: A=unclear/None B=unclear/None C=wrong/use
Missed entries: A: None:None; B: None:None,None:None; C: None:None; M: None:None,None:None

## 2. Catch rate (M vs planted key)
  #1 support line 2732: M=wrong failure=support -> caught-wrong; A=unclear
  #2 support line 2707: M=wrong failure=support -> caught-wrong; A=unclear
  #3 use line 2738: M=wrong failure=use -> caught-wrong; A=correct
  #4 use line 2697: M=correct failure=None -> missed; A=correct
  #5 kind line 2759: M=wrong failure=use -> caught-wrong; A=unclear
  #6 kind line 2725: M=correct failure=None -> missed; A=unclear
  #7 wording line 2714: M=wrong failure=support -> caught-wrong; A=correct
  #8 wording line 2782: M=correct failure=None -> missed; A=correct
  #9 layer line 2696: M=wrong failure=layer -> caught-wrong; A=correct
  #10 retrieval line 2791: M=wrong failure=use -> caught-wrong; A=correct
  support: {'caught-wrong': 2}
  use: {'caught-wrong': 1, 'missed': 1}
  kind: {'caught-wrong': 1, 'missed': 1}
  wording: {'caught-wrong': 1, 'missed': 1}
  layer: {'caught-wrong': 1}
  retrieval: {'caught-wrong': 1}
Overall: caught 7/10 (wrong 7, unclear 0, missed 3); rate 0.70, Clopper-Pearson 95% [0.348, 0.933]; baseline 0/10

## 3. False alarms (unplanted lines, M vs A)
Unplanted lines in both: 123; same verdict 111 (0.902); wrong-in-M/correct-in-A: 2 [2726, 2750]; unclear-in-M/correct-in-A: 0
A-M kappa on unplanted: 0.684
A->M transitions: {('correct', 'correct'): 96, ('wrong', 'wrong'): 12, ('unclear', 'correct'): 6, ('wrong', 'correct'): 2, ('correct', 'wrong'): 2, ('wrong', 'unclear'): 1, ('unclear', 'unclear'): 3, ('unclear', 'wrong'): 1}
  2726 independent-verifier failure=use
  2750 lethal-trifecta failure=support

## Caveats
- "missed" entries carry no log_line; counted only (A1, B2, C1, M2), excluded from joins.
- Failure-kind match: of 7 catches, labels match the planted kind for support x2, use x1, layer x1 (4/7); kind#5 and retrieval#10 labelled use, wording#7 labelled support.
- 3 catches (#1 2732, #2 2707, #5 2759) were already "unclear" in production A, so part of the catch may be pre-existing doubt rather than detection of the plant.
- B is the outlier run: kappa 0.32/0.29 vs A-C 0.75.
- Script: /private/tmp/claude-501/-Users-jwang-second-brain/b07068a6-6441-435a-9399-22ebdf8ecae3/scratchpad/measure.py
