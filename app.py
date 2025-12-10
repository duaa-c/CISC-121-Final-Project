import gradio as gr
# ------------------------------------------------------------------------------------------------- #
def parse_numbers(user_input: str):
    
    # Convert a string into a list of integers.
    
    if not user_input or user_input.strip() == "":
        raise ValueError("Please enter at least one number.")

    # Replace all the commas with spaces and split on the spaces
    parts = user_input.replace(",", " ").split()

    numbers = []
    for p in parts:
        try:
            numbers.append(int(p))
        except ValueError:
            raise ValueError( "'" + p + "' is not a valid integer. "
            + "Use only whole numbers separated by commas or spaces.")
    return numbers

# ------------------------------------------------------------------------------------------------- #
def bubble_sort(arr):

    # Do a bubble sort and return the steps and the final sorted list

    # Make a copy of the original list
    a = arr[:]
    steps = []

    n = len(a)
    steps.append("Starting list: " + str(a))

    # Add a "pass number" to show which pass number the program is showing
    for i in range(n):
        swapped = False
        steps.append("\n Pass number " + str(i + 1) + ":")

        # the last element is automatically in place after each pass
        # Show the user which two numbers are being compared.
        for j in range(0, n - 1 - i):
            steps.append("Comparing " + str(a[j]) + " and " + str(a[j + 1]))

            # If the left number is bigger than the right number, swap them
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
                
                # Record the swap
                steps.append("   Swapped  " + str(a))
            else:
                steps.append("   No swap needed")

        # The prgram made it through the entire pass with no swaps 
        if not swapped:
            steps.append(
                "List is already sorted"
            )
            break

    steps.append("\nFinal sorted list: " + str(a))
    return a, steps


# ------------------------------------------------------------------------------------------------- #
def run_bubble_sort(user_input: str):
    # Runs bubble sort and returns the results to the UI.

    try:
        numbers = parse_numbers(user_input)
    except ValueError as error:
        # Show the error in "Steps" and keep sorted list blank
        return "", "Error: " + str(error)

    # Run Bubble Sort and get both the sorted list and the step-by-step explanation
    sorted_list, steps = bubble_sort(numbers)

    # Change the sorted list into a string
    sorted_list_str = ", ".join(str(x) for x in sorted_list)

    # Join all steps into a single multi-line text block
    steps_text = "\n".join(steps)

    return sorted_list_str, steps_text



# ------------------------------------------------------------------------------------------------- #
with gr.Blocks(title="Bubble Sort Visualizer") as demo:
    gr.Markdown(
        """
        # Bubble Sort Visualizer
        Step 1: Enter a list of numbers separated with commas or spaces
        Step 2: Click "Sort with Bubble Sort" 
        The sorted list and every step will be shown below
        """
    )

    # Input row: textbox + button
    with gr.Row():
        input_box = gr.Textbox(
            label="Enter numbers with commas or spaces to seperate them",
            
        )
        sort_button = gr.Button("Sort with Bubble Sort", variant="primary")

    # Output area: final sorted list
    output_sorted = gr.Textbox(
        label="Sorted List",
        lines=1,
        interactive=False,
    )

    # Section heading for steps
    gr.Markdown("### Bubble Sort Steps")

    # Output area: full step-by-step 
    output_steps = gr.Textbox(
        label="Step-by-step Bubble Sort Process",
        lines=20,
        interactive=False,
    )

    # Connect button to function
    sort_button.click(
        fn=run_bubble_sort,
        inputs=input_box,
        outputs=[output_sorted, output_steps],
    )



# ------------------------------------------------------------------------------------------------- #
if __name__ == "__main__":
    demo.launch()
