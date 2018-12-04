# ASUS T101HA LXDE auto-rotate

1. `apt install iio-sensor-proxy` and `systemctl start iio-sensor-proxy`
1. copy `t101ha-rotate.py` to `/usr/bin`
1. link/copy `t101ha-rotate.service` to `/etc/systemd/user`
1. exec the following commands by user
   ```
   systemctl --user daemon-reload
   systemctl --user enable t101ha-rotate
   ```
