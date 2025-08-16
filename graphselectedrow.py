import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt

st.html("""
    <style>
        .stMainBlockContainer {
            max-width:350rem;
            max-hight:10rem;
        }
    </style>
    """
)


st.header('Graph by Selected Row')

data2 = {
    'Region': ['North', 'East', 'South', 'West', 'North', 'East'],
    'Product': ['CPU', 'Motherboard', 'HardDisk', 'GPU', 'CPU', 'GPU'],
    'Sales': [140, 120, 80, 600, 150, 620]
}



data = {'Category': ['A', 'B', 'C', 'D'],
        'Value': [220, 340, 125, 345],
        'Value1': [240, 20, 115, 352],
        'Value2': [220, 30, 115, 335],
        'Value3': [210, 60, 125, 365],
        'Value4': [120, 70, 215, 535]}



df = pd.DataFrame(data)

event = st.dataframe(
    df,
    on_select='rerun',  # activate selection
    selection_mode=['single-row', 'single-column']
)

selected_info = event['selection']
#st.text(selected_info)

st.markdown('**Selected dataframe**')
df_selected = df.loc[selected_info['rows']]
st.write(df_selected)
#st.header("Muhammad is the best")

#--------------------------------------------

mfa1 = df_selected[['Value', 'Value1','Value2','Value3','Value4',]]
#mfa2 = mfa1.iloc[[3]].T
mfa2 = mfa1.T
mmm = pd.DataFrame(mfa2)
#mfa2.columns = ['Name', 'ratio']
#mfa2.columns = ['Catary', 'Value']
#st.write(mmm)

 # df.shape[0] faster than len(df) or len(df.columns)? Since 1 ns (nanosecond) = 10

if not mmm.empty:
    
    mmm.columns = ['Age3333']
    #st.write(mmm)
    df_index = mmm.index
    #st.write(df_index)
    mmm['new_column'] = df_index
    name_list1 = mmm['new_column'].tolist()
    name_list2 = mmm['Age3333'].tolist()
    #st.write(mmm)
    fig = px.pie(mmm, values='Age3333', names='new_column', title='Selected item Distribution')
    # 3. Display the chart in Streamlit
    #st.title("Pie Chart Example in Streamlit")
    #st.write("Here's a pie chart showing the distribution of food groups:")
    st.plotly_chart(fig)
    st.bar_chart(mmm)
    st.pyplot(mmm.plot.barh(stacked=True).figure)
    #
    


#else:
#    print("DataFrame is empty.")
#if df.shape[0]>0 then 
 
#------------------------------------------------




if len(selected_info['rows']) and len(selected_info['columns']):
    st.markdown('**Cell value at intersection**')
    cell_value = df.loc[selected_info['rows'][0], selected_info['columns'][0]]
    #st.text(cell_value)
    
    
    
    
    
    