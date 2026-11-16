# PetClinic — Vagrant deployment

## Project overview

This project deploys the Spring PetClinic application on two Ubuntu virtual machines using **Vagrant** and **VirtualBox**:

- **`app` VM** — builds and runs the PetClinic application.
- **`db` VM** — runs MySQL and stores the application data.

Both VMs communicate over a private network. The application is forwarded to the host machine on port **8080**.

## Architecture

| VM | Hostname | Private IP | Services |
|---|---|---|---|
| `app` | `app-vm` | `192.168.56.10` | Java 8, Git, PetClinic |
| `db` | `db-vm` | `192.168.56.11` | MySQL Server |

Application URL (from the host): **http://localhost:8080**

The database is configured with database name `petclinic`, user `petuser`, and port `3306`.

## Repository structure

```text
stepproject1/
├── Vagrantfile
├── scripts/
│   ├── db.sh
│   └── vm.sh
└── screenshots/
    ├── initiation.png
    ├── repo_indication.png
    ├── install mysqlcline_to_show_connection.png
    ├── show_connection.png
    ├── aplication_functional.png
    └── users.png
```

## 1. Vagrantfile

The following Vagrantfile defines both VMs, their network configuration, resources, port forwarding, and provisioning scripts.

```ruby
# Vagrantfile
DB_NAME = ENV.fetch("DB_NAME", "petclinic")
DB_USER = ENV.fetch("DB_USER", "petuser")
DB_PASS = ENV.fetch("DB_PASS", "ChangeMe123")
DB_PORT = ENV.fetch("DB_PORT", "3306")
DB_IP   = "192.168.56.11"
APP_IP  = "192.168.56.10"
REPO_URL = ENV.fetch("REPO_URL", "https://github.com/VadymL-1/PetClinic.git")

Vagrant.configure("2") do |config|
  config.vm.synced_folder ".", "/vagrant", disabled: true
  config.vm.box = "cloud-image/ubuntu-26.04"

  config.vm.define "db" do |db|
    db.vm.hostname = "db-vm"
    db.vm.network "private_network", ip: DB_IP
    db.vm.provider "virtualbox" do |vb|
      vb.memory = 1024
    end
    db.vm.provision "shell", path: "scripts/db.sh",
      env: { "DB_NAME" => DB_NAME, "DB_USER" => DB_USER,
             "DB_PASS" => DB_PASS, "DB_IP" => DB_IP, "APP_IP" => APP_IP }
  end

  config.vm.define "app" do |app|
    app.vm.hostname = "app-vm"
    app.vm.network "private_network", ip: APP_IP
    app.vm.network "forwarded_port", guest: 8080, host: 8080
    app.vm.provider "virtualbox" do |vb|
      vb.memory = 2048
      vb.cpus = 2
    end
    app.vm.provision "shell", path: "scripts/vm.sh",
      env: { "DB_HOST" => DB_IP, "DB_PORT" => DB_PORT, "DB_NAME" => DB_NAME,
             "DB_USER" => DB_USER, "DB_PASS" => DB_PASS,
             "REPO_URL" => ENV.fetch("REPO_URL", "https://github.com/VadymL-1/PetClinic.git") }
  end
end
```

## 2. Start the environment

Run these commands from the directory containing the `Vagrantfile`.

Set the database credentials before provisioning. The screenshots show the password `StrongPass123`; use the same value if you want to reproduce that setup. The Vagrantfile default, when `DB_PASS` is not set, is `ChangeMe123`.

**Git Bash:**
```bash
export DB_NAME=petclinic
export DB_USER=petuser
export DB_PASS=StrongPass123
vagrant up
```

**PowerShell:**
```powershell
$env:DB_NAME = "petclinic"
$env:DB_USER = "petuser"
$env:DB_PASS = "StrongPass123"
vagrant up
```

Vagrant creates both VMs and runs the provisioning scripts automatically:

- `scripts/db.sh` installs MySQL, configures it to listen on `192.168.56.11`, creates the database and application user, and grants the user access to the database.
- `scripts/vm.sh` installs Java 8, Git, and netcat; clones the PetClinic repository; builds the application with Maven Wrapper; and starts the JAR with the MySQL Spring profile.


## 3. Git repository

The PetClinic source repository used by the provisioning script:

https://github.com/VadymL-1/PetClinic

The project repository and its contents are shown below.

![PetClinic Git repository](screenshots/repo_indication.png)

## 4. Database connectivity

The database VM is configured with the private IP `192.168.56.11`. The application VM uses `192.168.56.10` and connects to MySQL over port `3306`.

To verify the connection manually, SSH into the application VM:

```bash
vagrant ssh app
```

If the MySQL client is not installed, install it:

```bash
sudo apt-get update
sudo apt-get install -y mysql-client
```

Connect to the database hosted on the other VM:

```bash
mysql -h 192.168.56.11 -P 3306 -u petuser -p petclinic
```

Enter the password configured in `DB_PASS`. Then run a few checks:

```sql
SELECT USER(), CURRENT_USER(), DATABASE();
SHOW TABLES;
SELECT * FROM owners LIMIT 5;
```

The screenshots below show the MySQL client installation and a successful connection/query from the application VM.

![MySQL client installation](screenshots/install%20mysqlcline_to_show_connection.png)

![Connection to the remote MySQL database and query results](screenshots/show_connection.png)

## 5. Application on port 8080

After provisioning completes, open the application in a browser on the host:

**http://localhost:8080**

The application screenshot shows an owner record and a pet/visit section.

![PetClinic application running on port 8080](screenshots/aplication_functional.png)

## 6. Existing and newly added data

The owners page displays the existing records from the database together with the newly added owner **John Doe**. The screenshot also shows the associated pet record.

![Owners list with existing and added data](screenshots/users.png)

## 7. Manual steps and configuration notes

The deployment is primarily automated by the Vagrant provisioning scripts. The screenshots document these additional verification/setup actions:

1. Database environment variables were exported in the terminal before running `vagrant up`.
2. The MySQL client was installed in the application VM to test remote database connectivity.
3. The connection was tested manually using the MySQL command-line client and SQL queries.

No manual database creation or application build is required when provisioning succeeds; those tasks are handled by `scripts/db.sh` and `scripts/vm.sh`.

## Troubleshooting

- Check VM state with `vagrant status`.
- If provisioning fails, rerun it with `vagrant provision`.
- Check the application log inside the app VM:
  ```bash
  vagrant ssh app
  sudo tail -n 100 /home/appuser/petclinic.log
  ```
- Check MySQL on the database VM:
  ```bash
  vagrant ssh db
  sudo systemctl status mysql
  ```
- Confirm that the host port `8080` is not already in use.
- Ensure that the `DB_PASS` value used when starting Vagrant is the same password used for the database user.

