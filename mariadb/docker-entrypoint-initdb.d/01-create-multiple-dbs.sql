CREATE DATABASE customer_db;
CREATE DATABASE laptop_db;
CREATE DATABASE clothes_db;
CREATE DATABASE cart_db;

CREATE USER IF NOT EXISTS 'hyakkaten_user'@'%' IDENTIFIED BY 'hyakkaten_pass';
GRANT ALL PRIVILEGES ON staff_db.* TO 'hyakkaten_user'@'%';
GRANT ALL PRIVILEGES ON customer_db.* TO 'hyakkaten_user'@'%';
GRANT ALL PRIVILEGES ON laptop_db.* TO 'hyakkaten_user'@'%';
GRANT ALL PRIVILEGES ON clothes_db.* TO 'hyakkaten_user'@'%';
GRANT ALL PRIVILEGES ON cart_db.* TO 'hyakkaten_user'@'%';
FLUSH PRIVILEGES;
