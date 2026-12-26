from streamlit.testing.v1 import AppTest

at = AppTest.from_file("app.py").run()
assert not at.exception
assert at.title[0].value == "DataCheck"
assert at.metric[0].value == "100.0 %"

at.selectbox[0].select("students.csv").run()
assert not at.exception
assert at.metric[0].value == "92.3 %"
assert len(at.multiselect) == 1

at.selectbox[0].select("products.csv").run()
assert not at.exception
assert at.metric[0].value == "93.3 %"

at.selectbox[0].select("employees.csv").run()
assert not at.exception
assert at.metric[0].value == "95.5 %"

print("Dashboard tests passed")