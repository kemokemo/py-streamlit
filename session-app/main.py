import sys
import streamlit as st


class Counter:
    """A simple counter class to demonstrate session state."""
    value = 0

    def Add(self, increment_value: int) -> None:
        self.value += increment_value

    def f(self) -> int:
        return self.value
    

def increment_counter(increment_value: int = 1) -> None:
    st.session_state.counter.Add(increment_value)


def main() -> int:
    '''
    Refer to: https://docs.streamlit.io/develop/concepts/architecture/session-state
    '''
    st.title('Counter Object Example')
    if 'counter' not in st.session_state:
        st.session_state.counter = Counter()

    increment_value = st.number_input('Enter a value', value=0, step=1)

    st.button('Increment', on_click=increment_counter, args=(increment_value,))
    st.write('Count = ', st.session_state.counter.value)

    return 0


if __name__ == "__main__":
    sys.exit(main())
