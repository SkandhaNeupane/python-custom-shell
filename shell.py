import os #Used for interacting with the operating system, such as changing directories.
import subprocess #Used to run external commands and programs.
import getpass  #Used to get the current logged-in username securely.
import socket   #Used for network-related info, including hostnames.
import platform


def execute_input(command: str):
    command = command.strip() #Removes leading spaces and trailing spaces/newlines.

    if not command:
        return

    args = command.split() #Splits the command into a list of arguments based on spaces.
    os_type = platform.system().lower()


    # Built-in commands
    if args[0] == "cd":
        if len(args) < 2: #ensures a path is provided
            print("Path not provided")
            return
        try:
            os.chdir(args[1]) #Changes the current working directory to the specified path.
        except Exception as e:
            print(f"Error: {e}")
        return
    
    if args[0] == "ipconfig":
        if os_type != "windows":
            args = ["ifconfig"]   #Maps 'ipconfig' to 'ifconfig' on non-Windows systems.

    if args[0] == "tracert":
        if os_type != "windows":
            args = ["traceroute"] #Maps 'tracert' to 'traceroute' on non-Windows systems.

    if args[0] == "exit": #Exits the shell
        exit(0)

    # Execute external commands
    try:
        subprocess.run(args)
    except FileNotFoundError:
        print("Command not found")
    except Exception as e:
        print(f"Error: {e}")


def main():
    username = getpass.getuser()
    hostname = socket.gethostname()
    user_host = f"{username}@{hostname}"

    while True: #Main loop to continuously prompt for user input until exit.
        cwd = os.getcwd()
        prompt = f"{user_host}# {cwd}$ "

        try:
            command = input(prompt)
            execute_input(command)
        except KeyboardInterrupt:
            print()  # Handle Ctrl+C gracefully
        except EOFError:
            print()
            break


if __name__ == "__main__":
    main()
