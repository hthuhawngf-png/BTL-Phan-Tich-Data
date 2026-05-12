# -*- coding: utf-8 -*-
import pandas as pd
import matplotlib.pyplot as plt

# --- BƯỚC 1: ĐỌC DỮ LIỆU ---
df = pd.read_csv('data BTL.xlsx - Sheet1.csv')

print("Đã load xong dữ liệu! Tổng số dòng:", len(df))

# --- BƯỚC 2: PHÂN TÍCH & VẼ BIỂU ĐỒ ---
# Thiết lập font chữ Arial của Windows để hiển thị tiếng Việt không bị lỗi ô vuông
plt.rcParams['font.family'] = 'Arial' 

# 📊 Biểu đồ 1: Sản phẩm nào mang lại Doanh thu cao nhất?
doanh_thu_sp = df.groupby('Sản phẩm')['Thành tiền'].sum().sort_values()

plt.figure(figsize=(10, 5))
doanh_thu_sp.plot(kind='barh', color='skyblue')
plt.title('Tổng Doanh Thu Theo Từng Sản Phẩm')
plt.xlabel('Tổng Doanh Thu (VNĐ)')
plt.ylabel('Tên Sản Phẩm')
plt.tight_layout()
plt.show() 

# 📊 Biểu đồ 2: Tỷ lệ Trạng thái Đơn hàng (Thành công, Hủy, Đang giao...)
tinh_trang = df['Trạng thái'].value_counts()

plt.figure(figsize=(7, 7))
tinh_trang.plot(kind='pie', autopct='%1.1f%%', colors=['#66b3ff','#ff9999','#99ff99', '#ffcc99'])
plt.title('Tỷ Lệ Trạng Thái Đơn Hàng')
plt.ylabel('') 
plt.show() 

# 📊 Biểu đồ 3: Khu vực nào có nhiều đơn hàng nhất?
khu_vuc = df.groupby('Thành phố')['Đơn hàng'].count().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
khu_vuc.plot(kind='bar', color='coral')
plt.title('Số Lượng Đơn Hàng Theo Thành Phố')
plt.xlabel('Thành Phố')
plt.ylabel('Số lượng đơn')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# -*- coding: utf-8 -*-
import pandas as pd
import matplotlib.pyplot as plt

# --- BƯỚC 1: ĐỌC DỮ LIỆU ---
df = pd.read_csv('data BTL.xlsx - Sheet1.csv')
print("Đã load xong dữ liệu! Tổng số dòng:", len(df))

# --- BƯỚC 2: PHÂN TÍCH & VẼ BIỂU ĐỒ ---
plt.rcParams['font.family'] = 'Arial' 

# 📊 Biểu đồ 1
doanh_thu_sp = df.groupby('Sản phẩm')['Thành tiền'].sum().sort_values()
plt.figure(figsize=(10, 5))
doanh_thu_sp.plot(kind='barh', color='skyblue')
plt.title('Tổng Doanh Thu Theo Từng Sản Phẩm')
plt.xlabel('Tổng Doanh Thu (VNĐ)')
plt.ylabel('Tên Sản Phẩm')
plt.tight_layout()
# LỆNH TỰ LƯU ẢNH 1:
plt.savefig('1_doanh_thu.png', dpi=300) 
plt.show() 

# 📊 Biểu đồ 2
tinh_trang = df['Trạng thái'].value_counts()
plt.figure(figsize=(7, 7))
tinh_trang.plot(kind='pie', autopct='%1.1f%%', colors=['#66b3ff','#ff9999','#99ff99', '#ffcc99'])
plt.title('Tỷ Lệ Trạng Thái Đơn Hàng')
plt.ylabel('') 
# LỆNH TỰ LƯU ẢNH 2:
plt.savefig('2_trang_thai.png', dpi=300)
plt.show() 

# 📊 Biểu đồ 3
khu_vuc = df.groupby('Thành phố')['Đơn hàng'].count().sort_values(ascending=False)
plt.figure(figsize=(10, 5))
khu_vuc.plot(kind='bar', color='coral')
plt.title('Số Lượng Đơn Hàng Theo Thành Phố')
plt.xlabel('Thành Phố')
plt.ylabel('Số lượng đơn')
plt.xticks(rotation=45)
plt.tight_layout()
# LỆNH TỰ LƯU ẢNH 3:
plt.savefig('3_khu_vuc.png', dpi=300)
plt.show()
