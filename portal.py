import configparser

config = configparser.ConfigParser()
config.read("config/portal.ini")
print("clients:", ", ".join(config["clients"]))
