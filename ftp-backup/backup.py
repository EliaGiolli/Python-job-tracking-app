import ftputil
import ftplib
from dotenv import load_dotenv
import sys
import os

# Load variables from .env into the environment
load_dotenv()

class FtpSession(ftplib.FTP):

    def __init__(self, host, userid, password, port):
        """Act like ftplib.FTP's constructor but connect to another port."""
        ftplib.FTP.__init__(self)
        self.connect(host, port)
        self.login(userid, password)

if len(sys.argv) < 3:
    print(f"Usage: {sys.argv[0]} <ftp-user> <ftp-password>")
    sys.exit()

# the FTP address is the one from cv file explorer app
local_ftp_server = os.getenv("LOCAL_FTP_SERVER")
# .env files expose only strings, so we have to cast the int type
port = int(os.getenv("PORT"))
username = sys.argv[1]
password = sys.argv[2]
backup_from_path = 'device/DCIM/Camera'
backup_to_path = 'Camera'

# if the ./Camera folder does not exist, Python will create it
if not os.path.exists(backup_to_path):
    os.makedirs(backup_to_path)

# list the files from the login directory.
with ftputil.FTPHost(
    local_ftp_server, username, password, port=port, session_factory=FtpSession
) as host:
   host.chdir(backup_from_path)
   names = host.listdir(host.curdir)
   for name in names:
        if host.path.isfile(name):  
            target = os.path.join(backup_to_path, name)
            host.download(name, target)  
            print(name)