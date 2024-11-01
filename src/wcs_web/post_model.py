import streamlit as st
import requests

def post_model():
    st.header('任务提交')

    # 初始化或获取会话状态
    if 'tasks' not in st.session_state:
        st.session_state.tasks = []

    # 输入额外的库排号列表
    # 输入额外的库排号列表
    st.subheader('输入额外的库排号列表')
    # if 'warehouse_status_0' not in st.session_state:
    #     st.session_state.warehouse_status_0 = '0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0'
    if 'warehouse_status_1' not in st.session_state:
        st.session_state.warehouse_status_1 = '0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0'
    if 'warehouse_status_2' not in st.session_state:
        st.session_state.warehouse_status_2 = '0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0'
    # if 'warehouse_status_3' not in st.session_state:
    #     st.session_state.warehouse_status_3 = '0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0'
    
    # st.session_state.warehouse_status_0 = st.text_input('库排号列表 0 (用逗号分隔)', st.session_state.warehouse_status_0)
    st.session_state.warehouse_status_1 = st.text_input('库排号列表 1 (用逗号分隔)', st.session_state.warehouse_status_1)
    st.session_state.warehouse_status_2 = st.text_input('库排号列表 2 (用逗号分隔)', st.session_state.warehouse_status_2)
    # st.session_state.warehouse_status_3 = st.text_input('库排号列表 3 (用逗号分隔)', st.session_state.warehouse_status_3)
    
    # 输入基础信息
    st.subheader('输入任务详细信息')
    stacker_position = st.selectbox('堆垛机当前位置', options=list(range(60)), index=24)

    # 输入任务列表
    st.subheader('任务列表')
    n_tasks = st.number_input('任务数量', min_value=0, value=len(st.session_state.tasks), step=1, key='num_tasks')

    # 单独的按钮用于确认任务数量
    if st.button('确认任务数量'):
        st.session_state.tasks = [{'task_no': '', 'warehouseStatus': 1, 'task_type': 0, 'target': 0, 'in_pos':0, 'out_pos':0} for _ in range(n_tasks)]

    # 使用表单收集输入
    with st.form(key='tasks_form'):

        # 动态创建任务输入字段
        for i in range(len(st.session_state.tasks)):
            
            # 任务号输入
            st.session_state.tasks[i]['task_no'] = st.text_input(
                f"任务{i+1}", 
                value=st.session_state.tasks[i].get('task_no', ''), 
                placeholder="请输入任务号，如20230816163",
                key=f'task_no_{i}'  # 为每个输入分配唯一的key
            )
            
            # 库排号输入
            st.session_state.tasks[i]['warehouseStatus'] = st.selectbox(
                label=f"库排号 ('0 - 后排', '1 - 前排', '2 - 前排', '3 - 后排')",
                options=[0, 1, 2, 3],
                index=st.session_state.tasks[i].get('warehouseStatus', 0),  # 默认值
                key=f'warehouseStatus_{i}'  # 为每个选择框分配唯一的key
            )

            # 任务类型输入
            task_type = st.session_state.tasks[i].get('task_type', 1) - 1  # 将默认值设为1，然后减1适应0-based index
            if task_type not in [0, 1, 2]:  # 确保task_type落在有效范围
                task_type = 0  # 如果不在范围内，重置为默认值
            st.session_state.tasks[i]['task_type'] = st.selectbox(
                label=f"任务{i+1}类型 ('0 - 入库', '1 - 出库', '2 - 调拨')",
                options=[0, 1, 2],
                index=task_type,
                key=f'task_type_{i}'
            )
            
            # 任务目标位置输入
            st.session_state.tasks[i]['target'] = st.selectbox(
                f"任务{i+1}目标位置", 
                options=list(range(60)), 
                index=0 if st.session_state.tasks[i].get('target', None) is None else st.session_state.tasks[i].get('target')
            )
            # st.session_state.tasks[i]['target'] = st.number_input(f"任务{i+1}目标位置", min_value=0, value=st.session_state.tasks[i].get('target', 0), step=1, key=f'target_{i}')

            # 任务目标入库位置
            st.session_state.tasks[i]['in_pos'] = st.selectbox(
                f"任务{i+1}入库位置", 
                options=list(range(60)), 
                index=0 if st.session_state.tasks[i].get('in_pos', None) is None else st.session_state.tasks[i].get('in_pos')
            )

            # 任务目标出库库位置
            st.session_state.tasks[i]['out_pos'] = st.selectbox(
                f"任务{i+1}出库位置", 
                options=list(range(60)), 
                index=0 if st.session_state.tasks[i].get('out_pos', None) is None else st.session_state.tasks[i].get('out_pos')
            )

        # 提交按钮
        submit_button = st.form_submit_button('提交任务')

    # 当用户点击提交按钮时处理数据
    if submit_button:
        # 构建 JSON 数据
        tasks = [{'No': task['task_no'], 'Description': [{'warehouseStatus': task['warehouseStatus'],'Type': task['task_type'], 'target': task['target'], 'in_pos': task['in_pos'], 'out_pos': task['out_pos']}]} for task in st.session_state.tasks]
        
        # 将输入的字符串转换为列表
        # warehouse_status_list_0 = list(map(int, st.session_state.warehouse_status_0.split(','))) if st.session_state.warehouse_status_0 else []
        warehouse_status_list_1 = list(map(int, st.session_state.warehouse_status_1.split(','))) if st.session_state.warehouse_status_1 else []
        warehouse_status_list_2 = list(map(int, st.session_state.warehouse_status_2.split(','))) if st.session_state.warehouse_status_2 else []
        # warehouse_status_list_3 = list(map(int, st.session_state.warehouse_status_3.split(','))) if st.session_state.warehouse_status_3 else []
        
        # 构建整个请求的数据结构
        data = {
            "warehouseStatus": [
                # warehouse_status_list_0,
                warehouse_status_list_1,
                warehouse_status_list_2,
                # warehouse_status_list_3
            ],
            "StackerPosition": stacker_position,
            "Tasks": tasks
        }

        st.write('发送的JSON数据:')
        st.json(data)  # 显示将要发送的数据
        
        # 发送 POST 请求到 Flask 后端
        response = requests.post('http://127.0.0.1:5000', json=data)
        
        if response.status_code == 200:
            result = response.json()
            st.success('任务调度成功！返回最佳路径：')
            st.json(result)
        else:
            st.error(f'任务调度失败，状态码：{response.status_code}')
            st.write('响应内容：', response.text)