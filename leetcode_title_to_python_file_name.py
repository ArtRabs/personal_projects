def convert_title_to_python_file_name():

    input_title = input("Convert: ")

    title = input_title

    numbers = ""
    num_index = 0
    num_index_add = 0

    if title[0].isdigit():

        num_index_add = 1

        for num in title:

            if num.isdigit():

                numbers += num

                num_index += 1

            else:

                break

    converted_title = title.replace(" ", "_").lower()

    if num_index > 0:

        input_comment = input("Add comment? ")

    if input_comment == "":

        comment_title = title.replace(".", "")
        comment_link = title[num_index + num_index_add + 1:].replace(" ","-").lower()

        create_comment(comment_title, comment_link)

    return numbers + converted_title[num_index + num_index_add:] + ".py"


def create_comment(title, link):

    print(f"""# LeetCode {title}
# URL: https://leetcode.com/problems/{link}/
# Difficulty: Easy / Medium / Hard
# Language: Python 3.10+ 
""")


if __name__ == "__main__":

    print(convert_title_to_python_file_name())