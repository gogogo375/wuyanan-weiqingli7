import streamlit as st
from datetime import datetime, timedelta
from datetime import datetime, time
from io import StringIO
from PIL import Image
st.set_page_config(page_title='个人简历生成器',layout='wide')

c1,c2 = st.columns([1,2])
with c1:
    st.header("个人简历生成器")
    st.text("使用Streamlit创建您的个性化简历")
    st.subheader("个人信息表单")
    st.markdown('***')

    name = st.text_input('姓名', autocomplete='name')
    zhiwei = st.text_input('职位',autocomplete='zhiwei')
    number = st.text_input('电话')  
    youxiang= st.text_input('邮箱')
    date = st.date_input("出生日期")
    
    st.text("学历")
    def my_format_func(option):
         return f'选{option}'
    xueli =st.selectbox('学历',
                ['初中', '高中', '本科','高职','研究生','硕士'],
    label_visibility='collapsed',
)
    
    st.text("性别")
    gender = st.radio(
    '性别',
    ['男', '女', '其他'],
    horizontal=True,
    label_visibility='collapsed',
)

    language= st.multiselect(
    '语言能力',
            ['中文', '英语', '日语','西班牙语','俄语','法语'],
    max_selections=5)

    

    skill= st.multiselect(
    '技能',
    ['游泳', '唱歌', '跳舞', '弹琴', '吹箫'],
    ['游泳'],
    max_selections=5)

    experience= st.slider('工作经验（年）', 0, 30)
    st.markdown('***')
    st.text('上传图片')
    st.header('文件上传组件示例') 
    uploaded_img=st.file_uploader("选择一个图片",type=["jpg","jpeg","png","gif"])
    if uploaded_img is not None:
        img = Image.open(uploaded_img )

    
    jianli=st.text_area(label='个人简介：', placeholder='请输入您的个人简介')

with c2:
    st.subheader("简历实时预览")
    st.markdown('***')
    a1,a2 = st.columns(2)
    with a1:
       st.image(img)
       st.write('姓名：',name )
       st.write('职位：', zhiwei)
       st.write('电话：',number)
       st.write('邮箱：',youxiang)
       st.write("出生日期:", date)
       
    with a2:
        
       st.write(f'学历：{xueli}')
       st.write(f'性别：{gender}')
       s=''
       for i in language:
           s=s+i
       st.write("语言能力:",s, )
       
       st.write("工作经验: ", experience,'年')
       y=''
       for i in skill:
           y=y+i
       st.write('技能：', y)
    st.markdown('***')   
    st.write("个人简历:", jianli) 

       
    




                                   
