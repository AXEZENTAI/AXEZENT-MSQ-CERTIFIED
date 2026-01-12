# AXEZENT: Certified 3×3 Magic Square Generator

**Author:** Shawn Calvin Snelling  
**Email:** axezentai@gmail.com  
**Date:** January 12, 2026  
**License:** MIT (or preferred)

## 📜 Overview

This project contains a certified, parametric generator for all valid 3×3 magic squares, built from symbolic logic and fully verified via cryptographic hashing. A total of 6,400 configurations are generated and sealed for reproducibility.

## ✅ Files Included

- `magic3x3_solver.py` — Generator script using symbolic parameters (e, a, b)
- `results.txt` — All 6,400 valid squares produced
- `magic3x3.cert` — SHA256 hash cert of results
- `log.txt` — Full terminal log from execution
- `AXEZENT_MSQ_CERTIFIED.zip` — Archived bundle of all files
- `README.md` — This file

## 🔏 Certification

- Certified by: Shawn Calvin Snelling (AXEZENT AI)
- Verified via: `sha256sum results.txt > magic3x3.cert`
- Total Squares: 6,400
- Method: Parametric symbolic generator over integer ranges

## 🔗 Usage

```bash
python3 magic3x3_solver.py > results.txt
sha256sum results.txt > magic3x3.cert

