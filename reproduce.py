"""Print the constant-margin VNB comparison using reported-figures.csv."""

import csv
from decimal import Decimal
from pathlib import Path


data_path = Path(__file__).with_name('reported-figures.csv')
with data_path.open(encoding='utf-8', newline='') as source:
    rows = list(csv.DictReader(source))
by_period = {(row['company'], row['period']): row for row in rows}

print('Company and period       Baseline   Reported       Gap  Rounding allowance')
print('Amounts in INR crore')
for row in rows:
    if not row['comparison_period']:
        continue
    prior = by_period[row['company'], row['comparison_period']]
    scale = {'INR crore': Decimal('1'), 'INR billion': Decimal('100')}[row['unit']]
    half_amount_unit = {'INR crore': Decimal('0.5'), 'INR billion': Decimal('5')}[row['unit']]
    ape = Decimal(row['reported_ape']) * scale
    vnb = Decimal(row['reported_vnb']) * scale
    prior_margin = Decimal(prior['reported_margin_pct']) / 100
    baseline = ape * prior_margin
    gap = vnb - baseline
    rounding = (ape + half_amount_unit) * Decimal('0.0005') + half_amount_unit * (1 + prior_margin)
    label = f"{row['company']} {row['period']}"
    print(f'{label:24} {baseline:>9,.1f} {vnb:>10,.1f} {gap:>+9,.1f} {rounding:>19.1f}')
