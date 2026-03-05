#This code can remove IP addresses from an imported txt file. The removed IP addresses are referenced
#from what you put in the input of the function.

# Define a function named `update_file` with inputs: `import_file` and `remove_list`

def update_file(import_file, remove_list):

    #`with` statement to open the file with intention to read and store in variable 'file'
    with open(import_file, "r") as file:

        # Use `.read()` to read the imported file and store it in a variable named `ip_addresses`
        ip_addresses = file.read()

    # Use `.split()` to convert `ip_addresses` from a string to a list.
    # A list is needed so that we can parse each IP address.

    ip_addresses = ip_addresses.split()

    # Build iterative statement
    # Name loop variable `element`
    # Loop through `ip_addresses` to parse each IP address

    for element in ip_addresses:

        # Build conditional statement
        # If current element is in `remove_list`,
        # then current element should be removed from `ip_addresses`

        if element in remove_list:

            ip_addresses.remove(element)

    # Convert `ip_addresses` back to a string so that it can be written into the text file

    ip_addresses = " ".join(ip_addresses)

    # Build `with` statement to open the file with intention to write and store in file variable

    with open(import_file, "w") as file:

        # Rewrite the file, replacing its contents with `ip_addresses`

        file.write(ip_addresses)


# This is where the inputs are made
# Call `update_file()` and pass in "allow_list.txt" and a list of IP addresses to be removed
update_file("allowlist.csv", ["192.168.69.116", "192.168.140.81", "192.168.203.198"])

# Build `with` statement to read in the updated file
with open("allowlist.csv", "r") as file:
    # Read in the updated file and store the contents in `text`
    text = file.read()

# Display the contents of `text`
print(text)

# use split() to turn string into list. Need to turn into list so that
# we can add linebreaks for each element later
parts = text.split()

#turn back into string but with line breaks in between
formatted_text = "\n".join(parts)

print(formatted_text)