import sys
import streamlit as st


def increment_counter(increment_value: int = 1) -> None:
    st.session_state.count += increment_value


def main() -> int:
    '''
    Refer to: https://docs.streamlit.io/develop/concepts/architecture/session-state
    '''
    st.title('Counter Example')
    if 'count' not in st.session_state:
        st.session_state.count = 0

    increment_value = st.number_input('Enter a value', value=0, step=1)

    st.button('Increment', on_click=increment_counter, args=(increment_value,))
    st.write('Count = ', st.session_state.count)

    return 0


if __name__ == "__main__":
    sys.exit(main())
