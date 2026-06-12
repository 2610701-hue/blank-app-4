import streamlit as st

# 웹 페이지 제목 설정
st.title("🏥 환자 컨디션 지킴이")
st.markdown("---")

# 1. 입력부 (기존 input 대신 스트림릿 위젯 사용)
patient_name = st.text_input('환자의 이름을 적으세요:')

# 체온은 소수점(float)을 입력받으므로 number_input을 사용하고 step을 0.1로 설정합니다.
temperature = st.number_input('환자의 체온을 적으세요:', min_value=30.0, max_value=45.0, value=36.5, step=0.1)

st.markdown("---")

# 2. 출력 및 로직 처리부
# 이름이 입력되었을 때만 결과를 보여주도록 처리하면 웹 화면이 더 깔끔해집니다.
if patient_name:
    st.subheader("📋 환자 상태 정보 확인")
    st.write(f"**환자의 이름:** {patient_name}")
    st.write(f"**환자의 체온:** {temperature}°C")
    
    # 체온 조건문 로직 (기존 로직 유지)
    if temperature >= 37.5:
        # 고열 환자는 경고(warning) 스타일로 강조
        st.warning('🚨 고열 환자 입니다. 진료를 받아야 합니다.')
    else:
        # 정상 체온은 성공(success) 스타일로 초록색 강조
        st.success('✅ 정상 체온 입니다.')
        
    st.info('📢 환자 상태 확인 완료.')
else:
    st.info('👋 환자의 이름과 체온을 입력해 주세요.')