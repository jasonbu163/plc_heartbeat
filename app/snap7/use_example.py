import snap7
from snap7.util import set_int, set_bool, set_real, get_int, get_bool, get_real

def plc_connect(ip, rack=0, slot=1):
    client = snap7.client.Client()
    client.connect(ip, rack, slot)
    return client

def plc_con_close(client):
    client.disconnect()

plc = plc_connect('192.168.102.4', 0, 1)
print(bool(plc))

# DB2.DBW0
# DB2.DBX2.0
# DB2.DBD4

# 初始化数据点
def init_data_points():
    # 设置DB2.DBW0（名称：AAAint； 数据类型：Int）
    start_value_int = 3
    int_data = bytearray(2)
    set_int(int_data, 0, start_value_int)
    plc.db_write(2, 0, int_data)

    # 设置DB2.DBX2.0（名称：BBBbool； 数据类型：Bool）
    start_value_bool = False
    bool_data = bytearray(1)
    set_bool(bool_data, 0, 0, start_value_bool)
    plc.db_write(2, 2, bool_data)

    # 设置DB2.DBD4（名称：CCCreal； 数据类型：Real）
    start_value_real = 5.6
    real_data = bytearray(4)
    set_real(real_data, 0, start_value_real)
    plc.db_write(2, 4, real_data)

# 读取数据
def read_data():
    # 读取DB2.DBW0（Int）
    dbw0 = plc.db_read(2, 0, 2)
    word_value = get_int(dbw0, 0)
    print("DB2.DBW0 Value:", word_value)

    # 读取DB2.DBX2.0（Bool）
    dbx2_0 = plc.db_read(2, 2, 1)
    bool_value = get_bool(dbx2_0, 0, 0)
    print("DB2.DBX2.0 Value:", bool_value)

    # 读取DB2.DBD4（Real）
    dbd4 = plc.db_read(2, 4, 4)
    real_value = get_real(dbd4, 0)
    print("DB2.DBD4 Value:", real_value)

# 设置数据
def write_data():
    # 写入DB2.DBW0（Int）
    dbw0 = plc.db_read(2, 0, 2)
    new_int = 10  # 示例新整数值
    set_int(dbw0, 0, new_int)
    plc.db_write(2, 0, dbw0)

    # 写入DB2.DBX2.0（Bool）
    new_bool = True  # 示例新布尔值
    dbx2_0 = plc.db_read(2, 2, 1)
    set_bool(dbx2_0, 0, 0, new_bool)
    plc.db_write(2, 2, dbx2_0)

    # 写入DB2.DBD4（Real）
    new_real = 10.1  # 示例新实数值
    dbd4 = plc.db_read(2, 4, 4)
    set_real(dbd4, 0, new_real)
    plc.db_write(2, 4, dbd4)

# 初始化DB块
print('初始化节点')
init_data_points()

# 读取并显示数据
print('================================')
print('读取并显示数据')
read_data()

print('================================')
print('改并写入新数据')
# 修改并写入新数据
write_data()
# 再次读取并显示数据
read_data()

# 断开连接
plc_con_close(plc)
print('================================')
print('断开连接')