-- DROP DATABASE master_building;
CREATE DATABASE master_building CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
use master_building;
-- drop USER 'master_building_user'@'localhost';
CREATE USER 'master_building_user'@'localhost' IDENTIFIED BY 'Informatico12';
GRANT ALL PRIVILEGES ON master_building.* TO 'master_building_user'@'localhost';
FLUSH PRIVILEGES;


-- DROP DATABASE buildin_JAT;
CREATE DATABASE client_mbt CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
use client_3;
CREATE USER 'salve_building_user'@'localhost' IDENTIFIED BY 'Informatico12';
GRANT ALL PRIVILEGES ON client_mbt.* TO 'salve_building_user'@'localhost';
FLUSH PRIVILEGES;




