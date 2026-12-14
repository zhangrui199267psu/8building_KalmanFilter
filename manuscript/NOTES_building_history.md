# Building history from the uploaded documents and references

Sources read: the record sheets and repair folder in the uploaded archives (10号馆地震数据, 10号館データ), the 2005 High-Tech Research Center report (05-03-15-ハイテク報告書-船木.pdf, ref. r44), Cao et al. WCEE 2012 (r7), Xie et al. JAABE 2015 (r8), Tong et al. SHM 2017 (r10), Qiu 2013 thesis, Kasai et al. 2013 (r6) and Norio et al. 2011.
Not available locally: Cao et al. JAABE Part 2 (r9, retrofit strategy), Tong et al. 2023 papers (r11 long-term monitoring, r12, r13).

## Construction and early measurements (r44, r8)
- Main frame completed June 2002; partitions and finishes followed; building completed March 2003.
- Designed as a pure moment frame, "as flexible as possible", so that the dampers take the response reduction.
- Microtremor first frequencies (r44, Table 6): long side 1.050 Hz (frame only, no dampers, no finishes) and 1.125 Hz (completion, with dampers); short side 1.100 Hz and 1.025 Hz. (r8 quotes the same four values with the directions interchanged.)
- 2003-05-26 earthquake (MJ 7.1, off Miyagi, depth 72 km) two months after completion: building period about 1.1 s, damper peak 22 mm and 70 kN (r44).

## Frequencies 2003-2013 identified by Tong et al. (r10, ARX, EW)
| Record | 1F / 8F peak (gal) | f1 (Hz) |
|---|---|---|
| 2003-05-26 | 97 / 160 | 0.891 |
| 2005-08-16 | 114 / 152 | 0.865 |
| 2010-06-13 | 31 / 37 | 0.866 |
| 2011-03-09 | 31 / 128 | 0.851 |
| 2011-03-24 | 29 / 67 | 0.760 |
| 2011-04-07 | 190 / 331 | 0.756 |
| 2012-12-07 | 41 / 94 | 0.762 |
| 2013-08-04 | 75 / 37 | 0.808 |

At similar amplitude the EW frequency fell from 0.891 Hz (2003) to 0.865 Hz (2005) and then stayed constant to 2010, so the stiffer 2003 state found in this study belongs to the first two years of service. No document gives the cause. Possible causes (not verified): settling or cracking of non-structural elements in the first earthquakes (2003-05-26, 2003-07-26 northern Miyagi), and an increase of the floor mass as the building was occupied; the records cannot separate mass from stiffness.

## Repair (r10; repair folder)
- 2012-05-18 proposal (Xue, Onuma, Hori, Funaki): replace the damaged first-story dampers by rubber isolation bearings; the manufacturer had first proposed reinstalling dampers with a longer stroke, rejected because the same earthquake would break them again.
- 2012-06-11 Showa design check ND-12192: tin-plug laminated rubber bearing, φ300 mm, 26 layers of 2.25 mm, G = 0.39 N/mm², for the 1F and 2F braces; at ±100 mm: K2 = 0.40 MN/m, Qd = 38 kN, Keq = 0.82 MN/m, heq = 0.27; K1 = 112 K2.
- As built (r10): third- and fourth-story dampers reassembled and reinstalled September 2012; tin-plug rubber bearings in the first story completed mid-February 2013; fifth- to eighth-story dampers unchanged.
- Hence the 2012-12-07 record has no first-story devices, and the 2013-08-04 and all 2014-2017 records are after the complete retrofit.

## Records available but not yet analysed
- 2005-08-16 (file 050816-02, raw counts) - could be calibrated against the 2010-06-13 raw/converted pair.
- 2012-12-07 and 2013-08-04 (processed text and plots only).

## 2005-08-16 and 2012-12-07 records (analysed)

- The file previously used as "2005-08-16" (050816-01.csv) was a ~1 cm/s² aftershock of 2005-08-17; replaced by the real record (050816.csv, base 110 cm/s², 1F damper 18 mm / 55 kN). Glitches on both 8F accelerometers (46.5, 49.3, 50.6 s) are interpolated.
- 2005: EW f1 0.854 Hz against 0.866 Hz in 2003 at the same 8F peak (~157 cm/s²). Model classes: dampers intact (no-damper classes 33–37 log units below best in EW, 108 in NS), frame stiffer than the 2011-03-09 reference (s_k 1.06). Hierarchical event effect +2.0%.
- 2005 damper coefficients are 10–30% lower than in 2003 and 2011 in all four measured dampers (EW 1F c 327 vs 372 kN·s/m), with the same channel lags and no lost motion; possibly the summer temperature (only August record). Reported as record-to-record variation, not ageing.
- 2012-12-07 (no first-story devices): EW f1 0.749 Hz, equal to the 2011-aftershock relation at that amplitude (0.752 Hz). Hierarchical event effect +0.6% (post state).
- 2012 blind test of the model classes: without the frame-damping bound, eta is 0.67 (EW) and 1.02 (NS), with frame damping 0.4% and 0.2%. With the bound, NS selects C6 (eta < 0.09). In EW a free factor on the refurbished 3F/4F dampers (2.0 x the 8F law) gains 56 log units and leaves eta 0.26 with frame damping 0.2%. Hence eta up to ~0.25 can arise with no device.
- 2013-08-04 (after the bearings): EW f1 0.808 Hz at 36 cm/s²; included in the post-repair group (now 2013–2017).
- Not done: the validation pairs were not extended to 2005/2012.
