# 1v1: 7SSMM603 coursework session

Materials for a two-hour one-on-one session on the 7SSMM603 Research Methods data-analysis coursework (Fama–MacBeth regressions on the cross-section of US stock returns).

`kcl_rm603_jzl/index.html` is a single password-locked page. Its content is encrypted with AES-256-GCM (key derived with PBKDF2-SHA256, 600,000 iterations) and is only decrypted in the browser after the correct password is entered. Nothing readable is stored in this repository.

Open it at: https://pauletteliang09-cmyk.github.io/1v1/kcl_rm603_jzl/

What the page contains:

- a timed 2-hour session plan
- the coursework brief, decoded, with the marking split and its inconsistencies
- what to do and what not to do
- report structure with an interactive word budget
- an annotated, filterable literature map (follow / avoid notes)
- a comparison of candidate 7th variables
- data sources, variable construction and a Stata do-file skeleton
- econometric issues, an annotated report skeleton, a 7-day plan, a checklist and a self-check quiz

`build.py` re-encrypts an updated source file: `python3 build.py <password>` (the plaintext source is kept out of the repository).
