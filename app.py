import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Inflation vs Interest Rate Dashboard", layout="wide")
st.title(" Inflation vs Real Interest Rate Analysis")

df = pd.read_excel("C:\\Users\\Hp\\Desktop\\python project\\Book1.xlsx")
st.subheader("Dataset Preview")
st.dataframe(df)

st.subheader("Trends Over the Years")
fig_trend = px.line(
    df,
    x="year",
    y=["Real interest rate (%)", "Inflation"],
    markers=True,
    title="Inflation & Real Interest Rate Over Time"
)
fig_trend.update_layout(width=600, height=350)
st.plotly_chart(fig_trend, use_container_width=False)
st.markdown("""
**Economic Comment:**  
- Higher interest rates usually reduce inflation.  
- Sharp drops in interest rates (2021) coincide with higher inflation, reflecting monetary policy effects.
""")

st.subheader("Correlation Matrix")
corr = df.corr(numeric_only=True)
fig_corr = px.imshow(
    corr,
    text_auto=True,
    color_continuous_scale='RdBu_r',
    title="Correlation Matrix"
)
fig_corr.update_layout(width=500, height=350)
st.plotly_chart(fig_corr, use_container_width=False)

r1 = corr.loc['Inflation', 'Real interest rate (%)']
r2 = corr.loc['year', 'Real interest rate (%)']
r3 = corr.loc['year', 'Inflation']

st.markdown(f"""
**Interpretation:**
- Real Interest Rate vs Inflation: **{r1:.3f}** → strong negative relationship.
- Year vs Real Interest Rate: **{r2:.3f}** → moderate downward trend.
- Year vs Inflation: **{r3:.3f}** → slight upward trend.
""")

X = df[['Real interest rate (%)']]
y = df['Inflation']
model = LinearRegression()
model.fit(X, y)
df['Predicted'] = model.predict(X)

st.subheader("Linear Regression Analysis")
fig = px.scatter(
    df,
    x='Real interest rate (%)',
    y='Inflation',
    color_discrete_sequence=['blue'],
    labels={'Inflation':'Inflation (%)','Real interest rate (%)':'Interest Rate (%)'},
    hover_data=['year'],
    title='Inflation vs Real Interest Rate'
)
fig.add_traces(px.line(df, x='Real interest rate (%)', y='Predicted', color_discrete_sequence=['red']).data)
fig.update_layout(width=600, height=400)
st.plotly_chart(fig, use_container_width=False)

intercept = model.intercept_
coefficient = model.coef_[0]
r_squared = model.score(X, y)

st.write("Intercept (inflation when interest rate = 0%):", round(intercept, 3))
st.write("Coefficient (change in inflation per 1% interest rate):", round(coefficient, 3))
st.write("R-squared (how well the model fits):", round(r_squared, 3))

st.subheader("Inflation Prediction Tool")
rate = st.slider("Select Real Interest Rate (%)", 0.0, 10.0, 5.0, 0.1)
predicted = model.predict([[rate]])[0]
st.success(f"Predicted inflation at {rate}% interest rate: {predicted:.2f}%")
st.markdown("""
**Interpretation:**  
- Helps estimate inflation for different interest rates.  
- Useful for economic scenario analysis and policy decisions.
""")
st.markdown("---")
st.markdown("Crafted for easy insights and visualization. Data: 2013–2022")
