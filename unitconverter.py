import streamlit as st
All_Units = {
    "length" : ["km", "m", "dm", "cm", "mm", "foot", "inch"],
    "mass": ["t", "kg", "g", "mg", "ounce", "pound"],
    "temperature": ["c", "k", "f"]
}
def convert_length (value, from_unit, to_unit):
    conversions = {
        "km" : 1000,
        "m" : 1,
        "dm" : 0.1,
        "cm" : 0.01,
        "mm" : 0.001,
        "foot": 0.3048,
        "inch" : 0.0254
    }
    if from_unit in conversions and to_unit in conversions:
        factor_from = conversions[from_unit]
        factor_to = conversions[to_unit]
        interimcalc=value*factor_from
        length_result=interimcalc/factor_to
        return length_result
    else:
        st.write("Please only use units that can be converted: km, m, dm, cm, mm, foot, inch.")


def convert_mass (value, from_unit, to_unit):
    conversions ={
        "t" : 1000,
        "kg" : 1,
        "g" : 0.001,
        "mg" : 0.0001,
        "ounce": 0.0283,
        "pound" : 0.453592
    }
    if from_unit in conversions and to_unit in conversions:
        factor_from = conversions[from_unit]
        factor_to = conversions[to_unit]
        interimcalc=value*factor_from
        mass_result=interimcalc/factor_to
        return mass_result

    else:
        st.write("Please only use units that can be converted: t,kg,g,mg,ounce,pound.")



def convert_temp (value, from_unit, to_unit):
    to_celsius = {
        "c": lambda v: v,
        "f": lambda v: (v - 32) * 5/9,
        "k": lambda v: v-273.15,
    }
    from_celsius = {
        "c" :lambda v: v,
        "k": lambda v: v+ 273.15,
        "f":lambda v: v*9/5 +32,
    }

    if from_unit in to_celsius and to_unit in from_celsius:
        logic_to_celsius = to_celsius[from_unit]
        logic_from_celsius = from_celsius[to_unit]
        value_in_c =logic_to_celsius(value)
        result_temp = logic_from_celsius(value_in_c)
        return result_temp
    else:
        st.write("Please use the units: f, c or k.")
    
def main ():
    page_bg_img = '''<style>
    [data-testid="stAppViewContainer"] {
    background-image: url("https://media1.tenor.com/m/g0TdYZ1BMpgAAAAd/ishowspeed-meme.gif");
    background-size: cover;
    }
    </style>
    '''

    st.markdown(page_bg_img, unsafe_allow_html=True)
    st.title("Big Boss Unit-Converter")
    category = st.selectbox("Choose category you want to convert from:", list(All_Units.keys()))
    result = None

    value = st.number_input("Enter value here:", min_value=0.0, step=1.0)
    from_unit = st.selectbox("Enter Unit you want to convert from:", list(All_Units[category]))
    to_unit = st.selectbox("Enter Unit you want to convert to:", All_Units[category])

    if st.button("Calculate"):
        if category == "length":
            result = convert_length(value,from_unit, to_unit)
        elif category == "mass":
            result = convert_mass(value, from_unit, to_unit)
        elif category == "temperature":
            result = convert_temp(value, from_unit, to_unit)
        else:
            st.write(f"Not a valid unit. Please only use these units: {All_Units}.")
        if result ==None:
            st.write("Something didnt work right. Please try again")
        else:
            st.success(f"{value} {from_unit} are equal to {result} {to_unit}.")
    else:
        st.write("Please press the Calculate button")
    
    
    


main()
    


    


    





    




