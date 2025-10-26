import pandas as pd

# 读取本地CSV文件（请将文件路径替换为你的实际CSV文件路径）
# 若CSV文件与脚本在同一文件夹，直接写文件名；否则写绝对路径（如：'C:/data/location_data.csv'）
df = pd.read_csv('NYC_new_order.csv')  # 关键修改：从文件读取数据

# 1. 将原始时间戳解析为datetime对象（包含时区信息）
df['utcTimestamp'] = pd.to_datetime(df['utcTimestamp'], format='%a %b %d %H:%M:%S %z %Y')

# 2. 格式化为目标格式（YYYY-MM-DD HH:MM:SS）
df['utcTimestamp'] = df['utcTimestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')

# 输出结果（或保存到文件）
print(df)

# 保存处理后的结果到新CSV（可选）
df.to_csv('NYC_trajectory.csv', index=False)  # 保存路径可自定义