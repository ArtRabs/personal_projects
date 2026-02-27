def convert_title_to_python_file_name():

    input_title = input("")

    title = input_title

    return title.replace(" ", "_").lower() + ".py"

if __name__ == "__main__":

    print(convert_title_to_python_file_name())