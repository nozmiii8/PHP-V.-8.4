import os

commands = [
    "sudo apt update",
    "sudo apt install software-properties-common -y",
    "sudo add-apt-repository ppa:ondrej/php -y",
    "sudo apt update",
    "sudo apt install php8.4 -y",
    "sudo update-alternatives --set php /usr/bin/php8.4",
    "php -v"
]

for cmd in commands:
    print(f"Running: {cmd}")
    os.system(cmd)
