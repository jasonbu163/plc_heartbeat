import streamlit as st
from wcs_web.post_model import post_model

# Streamlit 页面标题
# st.title('ACO Algorithm Optimizer for Warehouse Path Planning')
st.title('仓库智能调度子系统')

################################################
# 侧边栏
################################################
page = st.sidebar.selectbox('选择模块', ['任务提交', '关于应用'])

################################################
# 任务提交
################################################
if page == '任务提交':
    post_model()

################################################
# About This APP
################################################
elif page == '关于应用':

    st.subheader('About This APP')
    st.write('This is a Flask-based web application that uses Streamlit to display data and interact with users.')