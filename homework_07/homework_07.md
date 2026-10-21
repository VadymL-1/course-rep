# Homework 07 --- Linux Administration

This submission contains screenshots, scripts, and configuration files
for three Linux administration tasks.

## Task 1 --- User Accounts, Groups, Permissions, and Log File

### 1. Create user accounts

![Creating user accounts](task1/useradd.png)

### 2. Create groups

![Creating groups](task1/addgroup.png)

### 3. Assign users to groups

![Adding users to groups](task1/add_users_to_group.png)

### 4. Set and verify default groups

![Setting developers as the default
group](task1/set_developers_as_default_group_for_all.png)

![Checking default groups](task1/check_default_groups.png)

### 5. Create home directories

![Creating home directories](task1/create_home_directory.png)
![Checking home directory ownership](task1/chown_for_home_dir.png)

### 6. Create `backupdev` and clone `dev1`'s home directory

![Creating backupdev and cloning dev1's home
directory](task1/add_backupdev+clone.png)

### 7. Create the shared project directory and set permissions

![Creating web_project and setting
permissions](task1/create_web_project+perm.png)

### 8. Set permissions for the log file

![Creating my.log and setting permissions](task1/mylog+permissions.png)

### Additional verification

![Verifying users](task1/confirm_users.png)

![Verifying groups](task1/confirm_group.png)

## Task 2 --- Disk Utilization Monitoring

The script checks root filesystem (`/`) utilization against a threshold
passed as its first argument. If usage is greater than the threshold, it
appends a timestamped warning to `/var/log/disk.log`.

### Script

See [`task2/check_disk.sh`](task2/check_disk.sh).

Example run:

``` bash
sudo bash /path/to/check_disk.sh 80
```

### 1. Crontab configuration

![Crontab configuration](task2/crontab_work.png)

The crontab file is included as [`task2/crontab`](task2/crontab). For
example, the job can run every five minutes with an 80% threshold:

``` cron
*/5 * * * * /home/disk_check.sh 80
```

Adjust the script path and threshold to match your setup.

### 2. Script execution

![Disk monitoring script running](task2/script_check.png)

### 3. Log file

The script writes warnings to `/var/log/disk.log` when root filesystem
usage exceeds the configured threshold.

## Task 3 --- Nginx Monitoring with Monit

### 1. Monit configuration

See [`task3/monit.config`](task3/monit.config).

### 2. Monit service status

![Monit service status](task3/monit_status.png)

### 3. Nginx web availability check

![Monit web check](task3/monit_web.png)

The configuration monitors Nginx and checks HTTP availability on
`127.0.0.1:80`. Refer to `task3/monit.config` for the exact rules used
in this submission.
