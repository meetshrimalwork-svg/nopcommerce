# from configparser import ConfigParser

# def readConfig(section, key):
#     config = ConfigParser(interpolation=None)
#     config.read("..\\ConfigurationData\\conf.ini", encoding='utf-8')
#     return config.get(section, key)


from configparser import ConfigParser
import os

def readConfig(section, key):
    config = ConfigParser(interpolation=None)

    # Dynamically calculate the full path
    base_dir = os.path.dirname(os.path.abspath(__file__))  # → Utilities/
    config_path = os.path.join(base_dir, '..', 'ConfigurationData', 'conf.ini')
    config.read(config_path, encoding='utf-8')

    return config.get(section, key)
