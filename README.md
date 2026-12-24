# HDFC Life and SBI Life · New-business value analysis

How far does premium growth go in explaining new-business value? This case study compares HDFC Life and SBI Life in FY26 and H1 FY27, using company disclosures for each period and its year-earlier comparison.

Start with the [research note](research-note.pdf) or open the [formula-based Excel workbook](research-workbook.xlsx). The [source figures](reported-figures.csv) retain each company's reporting units, and [reproduce.py](reproduce.py) regenerates the comparison using Python's standard library.

## Findings

| Company and period | Prior margin | VNB at prior margin | Reported VNB | Reported less baseline |
|---|---:|---:|---:|---:|
| HDFC Life FY26 | 25.6% | ₹4,260.1 crore | ₹4,034.0 crore | −₹226.1 crore |
| SBI Life FY26 | 27.8% | ₹6,747.1 crore | ₹6,670.0 crore | −₹77.1 crore |
| HDFC Life H1 FY27 | 24.5% | ₹2,020.0 crore | ₹2,037.0 crore | +₹17.0 crore |
| SBI Life H1 FY27 | 27.8% | ₹3,266.5 crore | ₹3,270.0 crore | +₹3.5 crore |

- **HDFC Life FY26.** The reported margin fell 140 bps, from 25.6% to 24.2%. Management reported a 25.5% margin excluding the combined effects of GST and surrender-rule changes, a 130 bps difference from the reported margin. [FY26 results, pp. 2–3](https://www.hdfclife.com/content/dam/hdfclifeinsurancecompany/about-us/pdf/investor-relations/financial-information/Quarterly-financial-results/HDFC-Life-12M-FY2026-Press-Release.pdf#page=2)
- **SBI Life H1 FY27.** The ₹3.5 crore gap is within the approximate allowance for disclosure rounding. Management's margin bridge shows +80 bps from mix and profile and +70 bps from economic assumptions, offset by −50 bps from operating assumptions and −90 bps from GST. The four effects sum to +10 bps. [H1 FY27 investor presentation, p. 15](https://www.sbilife.co.in/documents/d/sbil/SBI%2BLife%2BInvestor%2BPresentation%2BH1%2BFY27#page=15)
- **Where SBI Life's volume growth came from.** Group protection APE rose from ₹6.8 billion to ₹16.0 billion, contributing about **50%** of the ₹18.3 billion increase in total APE. That is a contribution to premium volume. The company reports its VNB margin bridge at the overall business level. [H1 FY27 investor presentation, pp. 15 and 34](https://www.sbilife.co.in/documents/d/sbil/SBI%2BLife%2BInvestor%2BPresentation%2BH1%2BFY27#page=34)

## Method

1. Use total annualised premium equivalent (APE), a measure of new policy sales, and the issuer's reported value of new business (VNB) and VNB margin. Convert SBI Life's amounts from ₹ billion to ₹ crore using a factor of 100.
2. Compute the baseline as current reported APE multiplied by the reported VNB margin from the comparable prior period. The gap is reported VNB minus this baseline. FY26 uses FY25's margin, and H1 FY27 uses H1 FY26's margin.
3. Check the gap against the precision of published values. The estimated allowance lets each amount vary by half its smallest reported unit and each margin by half of 0.1 percentage point.

The baseline uses current APE that was already reported. Its purpose is to isolate the effect of carrying the prior margin forward. The next check is whether VNB growth keeps pace with APE in the next like-for-like release. If a meaningful gap reopens, look for new disclosures about product mix, GST and other assumptions.

## Reproduce the comparison

```sh
python reproduce.py
```

The CSV records the issuer links and page references for each input. The financial disclosures are linked to their original publishers.
