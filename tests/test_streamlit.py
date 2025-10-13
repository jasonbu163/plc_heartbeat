import streamlit as st

class Car:
    def __init__(self, xy_flag, cur_posi):
        
        self.xy_flag = xy_flag # 轮子状态
        self.cur_posi = cur_posi # 当前坐标(x, y)
        # self.cur_level = cur_level # 当前楼层

    def display_all(self):
        print("==========================")
        print("= 打印当前车辆基本属性")
        print("= 当前车辆位置：", self.cur_posi)
        # print("= 当前楼层：", self.cur_level)
        print("= 当前车轮状态：", self.xy_flag)
        print("==========================")

    def switch_xy(self, path):
        if path[0][1] == path[1][1]:
            flag = 6
            return flag
        elif path[0][0] == path[1][0]:
            flag =5
            return flag


    def point_to_point(self, a, b):
        # 起点和终点不在过道上
        if a[0] != 4 and b[0] != 4:
            if a[1] != b[1]:
                a_point = a
                b_point = (4, a[1])
                c_point = (4, b[1])
                d_point = b

                path_1 = [a_point, b_point]
                full_path_1 = [self.switch_xy(path_1), path_1]

                path_2 = [b_point, c_point]
                full_path_2 = [self.switch_xy(path_2), path_2]

                path_3 = [c_point, d_point]
                full_path_3 = [self.switch_xy(path_3), path_3]

                path_list = [full_path_1, full_path_2, full_path_3]

                return d_point, path_list
            
            else:
                a_point = a
                b_point = b

                path_1 = [a,b]
                full_path_1 = [self.switch_xy(path_1), path_1]

                path_list = [full_path_1]

                return b_point, path_list

        # 起点在过道上
        elif a[0] == 4 and b[0] != 4:
            a_point = a
            b_point = (4, b[1])
            c_point = b
            path_1 = [a_point, b_point]
            full_path_1 = [self.switch_xy(path_1), path_1]

            path_2 = [b_point, c_point]
            full_path_2 = [self.switch_xy(path_2), path_2]

            path_list = [full_path_1, full_path_2]

            return c_point, path_list
        
        # 终点点在过道上
        elif a[0] != 4 and b[0] == 4:
            a_point = a
            b_point = (4, a[1])
            c_point = b
            path_1 = [a_point, b_point]
            full_path_1 = [self.switch_xy(path_1), path_1]

            path_2 = [b_point, c_point]
            full_path_2 = [self.switch_xy(path_2), path_2]

            path_list = [path_1,path_2]

            return c_point, path_list
            
        else:
            a_point = a
            b_point = b
            path_1 = [a,b]
            full_path_1 = [self.switch_xy(path_1), path_1]

            path_list = [full_path_1]
            return b_point, path_list


map = [
    (1,1),(1,2),(1,3),(1,4),(1,5),
    (2,1),(2,2),(2,3),(2,4),(2,5),
    (3,1),(3,2),(3,3),(3,4),(3,5),
    (4,1),(4,2),(4,3),(4,4),(4,5),
    (5,1),(5,2),(5,3),(5,4),(5,5),
]

# print(map[0][0])

# 创建一个Car对象，并初始化
car = Car(xy_flag=5, cur_posi=(1,1))
car.display_all()

st.markdown(f"{map[0:5]}")
st.markdown(f"{map[5:10]}")
st.markdown(f"{map[10:15]}")
st.markdown(f"{map[15:20]}")
st.markdown(f"{map[20:25]}")


with st.form(key="point"):
    a = st.selectbox("选择A点的坐标", options=map)
    b = st.selectbox("选择b点的坐标", options=map)
    submit_form = st.form_submit_button(label="提交")

    if submit_form:
        car.cur_posi, path_list = car.point_to_point(a,b)
        st.markdown(path_list)

# car.display_all()