"""Minimal reproducible example, run from baseline or candidate using PYTHONPATH=."""
import sys
import hvplot.pandas
import hvplot
import holoviews as hv
import pandas as pd

df = pd.DataFrame({
    'Scenario': ['Baseline', 'Baseline', 'Alternative', 'Alternative'],
    'Asset': ['Wind', 'Solar', 'Wind', 'Solar'],
    'Value': [2, 4, 3, 5],
})
hvplot.extension('matplotlib')
plot = df.hvplot.bar(x='Scenario', y='Value', by='Asset', multi_level=False)
rendered = hv.renderer('matplotlib').get_plot(plot)
print('multi_level:', rendered.multi_level)
rendered.state.savefig(sys.argv[1], dpi=140, bbox_inches='tight')
