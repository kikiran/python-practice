
def update_server_config(path_file, key, value):
    
    with open(path_file, "r") as file:
        lines = file.readlines()

    with open(path_file, "w") as file:
        for line in lines:
            if key in line:
                file.write(key + "=" + value + "\n")
            else:
                file.write(line)


update_server_config('server.conf', "port", "22")
