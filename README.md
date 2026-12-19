<img width="100%" src="./portfolio/signature.svg" alt="Baby Ramakrishna Kadimi • IT Programmer in FinTech Quality Assurance • Kuwait">

I test what happens when a payment times out and a customer tries again.

<details>
<summary><strong>QA case study</strong> · Two requests, one voucher</summary>

A customer buys a **5.000 KWD** voucher. The first request succeeds, but the response times out. The customer retries with the same reference, <code>DEMO-07</code>.

| Check | Before purchase | After both requests |
|:--|--:|--:|
| Wallet balance | 20.000 KWD | 15.000 KWD |
| Available vouchers | 8 | 7 |
| Posted purchases for this reference | 0 | 1 |
| Unique vouchers issued | 0 | 1 |

A correct wallet balance can still hide a stock error. I check each record independently. The [five Python tests](./examples/test_retry.py) use synthetic ledger entries to demonstrate how to catch double charges, extra stock deductions and missing vouchers.

</details>

<h3>Selected projects</h3>

<p align="center">
<a href="https://ramakrishnakadimi.github.io/CampusCab/"><img width="32%" src="./portfolio/cab.svg" alt="Open CampusCab ride simulator in C# and Blazor"></a>
<a href="https://github.com/ramakrishnakadimi/IPL-Analytics-Dashboard/blob/main/IPL-2023.png"><img width="32%" src="./portfolio/ipl.svg" alt="View the IPL 2023 Excel dashboard"></a>
<a href="https://github.com/ramakrishnakadimi/Ai-Trainer"><img width="32%" src="./portfolio/trainer.svg" alt="Explore AI Fitness Trainer in Python and MediaPipe"></a>
</p>

<details>
<summary>Source code and Excel workbook</summary>

- <a href="https://github.com/ramakrishnakadimi/CampusCab"><strong>CampusCab</strong></a> — Compare fares, map routes and schedule rides in a browser-based simulator.
- <a href="https://github.com/ramakrishnakadimi/IPL-Analytics-Dashboard"><strong>IPL 2023</strong></a> — Compare 209 players across 74 matches. <a href="https://github.com/ramakrishnakadimi/IPL-Analytics-Dashboard/raw/refs/heads/main/IPL-2023.xlsx">Download the Excel workbook</a>.
- <a href="https://github.com/ramakrishnakadimi/Ai-Trainer"><strong>AI Fitness Trainer</strong></a> — Count exercise repetitions from body landmarks in video using OpenCV and MediaPipe.

</details>

<h3>Experience · Dec 2025 – Present</h3>

<table>
<tr><td width="50%" valign="top"><strong>Klickpay · Payments</strong><br>I test Apple Pay and payment APIs, then reconcile transactions against merchant reports.</td><td width="50%" valign="top"><strong>MAAK · Digital vouchers</strong><br>I test three API versions and trace how failed or repeated purchases affect wallets and stock.</td></tr>
</table>

<p><a href="https://www.linkedin.com/in/brkrishna1215/"><strong>LinkedIn</strong></a> &nbsp; · &nbsp; Postman, SQL &amp; Git &nbsp; · &nbsp; Learning Selenium &amp; pytest &nbsp; · &nbsp; Lovely Professional University</p>
