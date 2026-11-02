-- DROP DATABASE master_building;
CREATE DATABASE master_building CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
use master_building;
-- drop USER 'master_building_user'@'localhost';
CREATE USER 'master_building_user'@'localhost' IDENTIFIED BY 'Informatico12';
GRANT ALL PRIVILEGES ON master_building.* TO 'master_building_user'@'localhost';
FLUSH PRIVILEGES;


CREATE TABLE building (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(30) NOT NULL,
    description VARCHAR(1000) NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE contact (
    id INT AUTO_INCREMENT PRIMARY KEY,
    phone VARCHAR(30) NOT NULL UNIQUE,
    email VARCHAR(50) NULL,
    website VARCHAR(100) NULL,
    building_id INT NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_contact_building
        FOREIGN KEY (building_id)
        REFERENCES building(id)
);

CREATE TABLE address (
    id INT AUTO_INCREMENT PRIMARY KEY,
    province VARCHAR(40) NOT NULL,
    city VARCHAR(40) NOT NULL,
    neighborhood VARCHAR(100) NULL,
    avenue VARCHAR(100) NULL,
    number VARCHAR(60) NULL,
    building_id INT NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_address_building
        FOREIGN KEY (building_id)
        REFERENCES building(id)
);

CREATE TABLE employee (
    id INT AUTO_INCREMENT PRIMARY KEY,
    code VARCHAR(10) NOT NULL UNIQUE,
    name VARCHAR(30) NOT NULL,
    surname VARCHAR(50) NOT NULL,
    description VARCHAR(1000) NULL,
    building_id INT NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_employee_building
        FOREIGN KEY (building_id)
        REFERENCES building(id)
);

CREATE TABLE department (
    id INT AUTO_INCREMENT PRIMARY KEY,
    code VARCHAR(10) NOT NULL UNIQUE,
    name VARCHAR(50) NOT NULL,
    description VARCHAR(1000) NULL,
    building_id INT NOT NULL,
    is_Active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_department_building
        FOREIGN KEY (building_id)
        REFERENCES building(id)
);

CREATE TABLE department_employee (
    department_id INT NOT NULL,
    employee_id INT NOT NULL,
    position VARCHAR(50) NOT NULL,
    initial_date DATE NOT NULL,
    final_date DATE NULL,
    description VARCHAR(1000) NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    PRIMARY KEY (department_id, employee_id),

    CONSTRAINT fk_department_employee_department
        FOREIGN KEY (department_id)
        REFERENCES department(id),

    CONSTRAINT fk_department_employee_employee
        FOREIGN KEY (employee_id)
        REFERENCES employee(id)
);

CREATE TABLE user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(15) NOT NULL,
    password VARCHAR(500) NOT NULL,
    description VARCHAR(1000) NULL,
    employee_id INT NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_employee_user_employee
        FOREIGN KEY (employee_id)
        REFERENCES employee(id)
);

CREATE TABLE user_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    action VARCHAR(255) NOT NULL,
    accessed_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_user_history_user
        FOREIGN KEY (user_id)
        REFERENCES user(id)
);

CREATE TABLE user_buildings (
	user_id INT NOT NULL,
    building_id INT NOT NULL,
    description VARCHAR(1000) NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_user_buildings_user
        FOREIGN KEY (user_id)
        REFERENCES user(id),
	CONSTRAINT fk_user_buildings_building
        FOREIGN KEY (building_id)
        REFERENCES building(id),
        primary key(user_id,building_id)
);

CREATE TABLE building_databases (
    building_id INT NOT NULL,
    database_name VARCHAR(100) not NULL,
    connection_config_id INT NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

	CONSTRAINT fk_building_databases_building
        FOREIGN KEY (building_id)
        REFERENCES building(id),
        primary key(building_id,database_name)
);

show tables;
-- DROP DATABASE buildin_JAT;
CREATE DATABASE client_mbt CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
use client_3;
CREATE USER 'salve_building_user'@'localhost' IDENTIFIED BY 'Informatico12';
GRANT ALL PRIVILEGES ON client_mbt.* TO 'salve_building_user'@'localhost';
FLUSH PRIVILEGES;



USE master_building;

START TRANSACTION;

-- 1. Criar um edifício de teste.
INSERT INTO building (
    name,
    description,
    is_active
) VALUES (
    'Edificio Teste 01',
    'Edificio usado para testar o acesso multi-base de dados',
    TRUE
);

SET @building_id = LAST_INSERT_ID();


-- 2. Criar um funcionário associado ao edifício.
INSERT INTO employee (
    code,
    name,
    surname,
    description,
    building_id,
    is_active
) VALUES (
    'TST0001',
    'Amilcar',
    'Teste',
    'Funcionario de teste',
    @building_id,
    TRUE
);

SET @employee_id = LAST_INSERT_ID();


-- 3. Criar um utilizador de teste.
-- Substituir o valor de password por um hash válido
-- gerado pelo mecanismo de autenticação do projecto.
INSERT INTO `user` (
    username,
    password,
    description,
    employee_id,
    is_active
) VALUES (
    'teste_master',
    'SUBSTITUIR_POR_HASH_VALIDO',
    'Utilizador de teste multi-tenant',
    @employee_id,
    TRUE
);

SET @user_id = LAST_INSERT_ID();


-- 4. Associar o utilizador ao edifício.
INSERT INTO user_buildings (
    user_id,
    building_id,
    description,
    is_active
) VALUES (
    @user_id,
    @building_id,
    'Acesso ao edificio de teste',
    TRUE
);


-- 5. Associar o edifício à sua base operacional.
-- A base building_1 deve existir previamente no MySQL.
INSERT INTO building_databases (
    building_id,
    database_name,
    connection_config_id,
    is_active
) VALUES (
    @building_id,
    'building_1',
    1,
    TRUE
);

COMMIT;

-- Consultar os dados criados.
SELECT
    u.id AS user_id,
    u.username,
    u.is_active AS user_active,
    e.id AS employee_id,
    b.id AS building_id,
    b.name AS building_name,
    ub.is_active AS association_active,
    bd.database_name,
    bd.is_active AS database_active
FROM `user` u
JOIN employee e
    ON e.id = u.employee_id
JOIN user_buildings ub
    ON ub.user_id = u.id
JOIN building b
    ON b.id = ub.building_id
JOIN building_databases bd
    ON bd.building_id = b.id
WHERE u.username = 'teste_master';

