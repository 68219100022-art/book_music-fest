import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="BOOKING MUSIC FEST",
    page_icon=""
)

#กำหนดราคาบริการ
prices = {
    "นวดไทย":300,
    "นวดน้ำมัน":500,
    "นวดอโรม่า":700
}

#แสดงหัวข้อเว็บไซต์
st.title("BOOKING MUSTC FEST")
st.write("ระบบจองคิวร้านสปาออนไลน์")

st.divider()

#แสดงบริการ
st.subheader("บริการของเรา")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("นวดไทย")
  st.write("300 บาท")

with col2:
  st.info("นวดน้ำมัน")
  st.write("500 บาท")

with col3:
  st.info("นวดอาโรม่า")
  st.write("700 บาท")

st.divider()

#แบบฟอร์มจองคิว
st.subheader("แบบฟอร์มจองคิว")
name = st.text_input("ชื่อผู้จอง")
ticket = st.selectbox(
    "เลือกบริการ",
    ["Standard","VIP","Premium"]
)
quantity = st.number_input(
    "เลือกวันที่การจอง",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อตั๋ว: ",price,"บาท")
st.write("จำนวน: ",quantity,"ใบ")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("จำนวนผู้ใช้บริการ"):
  if name == " ":
    st.error("ยืนยันการจอง")
  else:
    st.success("กรุณากรอกชื่อผู้จอง!")

    st.subheader("จองคิวสำเร็จ")

    st.write("ชื่อผู้จอง:",name)
    st.write("บริการ:",ticket)
    st.write("วันที่:",quantity,"ใบ")
    st.write("เวลา:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("BOOKING MUSIC FESTIVAL")
