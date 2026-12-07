import pandas as pd
import statsmodels.api as sm

def _print_model_summary(model, title, **kwargs):
    print(title, "N =", int(model.nobs), "R2 =", float(model.rsquared))

def build_ols_models_1_to_3(df, publisher_dummy_prefix='Pub'):
    """Independent design-matrix implementation of Models 1–3."""
    required = ['Log_RetractionDelay', 'TeamSize', 'InstitutionCounts', 'CountryCounts', 'SubjectCounts', 'ReasonCounts', 'Publisher_Cat']
    df_clean = df.dropna(subset=required).copy()
    print(f'Model estimation sample after required-variable checks: {len(df_clean):,}')
    all_categories = ['Other'] + [c for c in df_clean['Publisher_Cat'].unique() if c != 'Other']
    df_clean['Publisher_Cat'] = pd.Categorical(df_clean['Publisher_Cat'], categories=all_categories)
    publisher_dummies = pd.get_dummies(df_clean['Publisher_Cat'], prefix=publisher_dummy_prefix, drop_first=True, dtype=int)
    y = df_clean['Log_RetractionDelay']
    X1 = sm.add_constant(df_clean[['TeamSize']])
    model1 = sm.OLS(y, X1).fit(cov_type='HC3')
    X2 = sm.add_constant(df_clean[['TeamSize', 'InstitutionCounts', 'CountryCounts', 'SubjectCounts', 'ReasonCounts']])
    model2 = sm.OLS(y, X2).fit(cov_type='HC3')
    X3_base = df_clean[['TeamSize', 'InstitutionCounts', 'CountryCounts', 'SubjectCounts', 'ReasonCounts']]
    X3 = sm.add_constant(pd.concat([X3_base, publisher_dummies], axis=1))
    model3 = sm.OLS(y, X3).fit(cov_type='HC3')
    _print_model_summary(model1, 'Model 1 (TeamSize only)')
    _print_model_summary(model2, 'Model 2 (+ collaboration & complexity)')
    _print_model_summary(model3, 'Model 3 (+ publisher FE)', extra_vars=list(publisher_dummies.columns))
    return ({'Model1': model1, 'Model2': model2, 'Model3': model3}, df_clean, X3)
