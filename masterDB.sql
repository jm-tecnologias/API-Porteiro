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
use building_jat;



DROP TRIGGER IF EXISTS TG_updateVisitorStatus;
DELIMITER //
CREATE TRIGGER TG_updateVisitorStatus
AFTER INSERT ON visitor_check_in_out
FOR EACH ROW
BEGIN
	DECLARE inviteStatus varchar(20);
    
    SELECT status INTO inviteStatus FROM visitor WHERE id=NEW.visitor_id;
	-- ANTES DE ACTUALIZAR DEVE VERIFICAR SE:
    -- 1. O CONVITE NAO EXPIROU
    -- 2. O CONVINTE NAO FOI CANCELADO
    -- 2. O CONVINTE NAO FOI Concluída
    -- IF inviteStatus != 'Convite Expirado'
	-- 		AND inviteStatus != 'Convite Cancelado' 
	-- 		AND inviteStatus != 'Visita Concluída'
	-- 	THEN OU
    IF inviteStatus NOT IN ('Convite Expirado', 'Convite Cancelado', 'Visita Concluída') THEN
		IF NEW.status = 'Check-in' THEN
			UPDATE visitor 
			SET status='Esperando Check-Out' 
			WHERE id=NEW.visitor_id;
		ELSEIF NEW.status = 'Check-out' THEN
			UPDATE visitor 
			SET status='Visita Concluída' 
			WHERE id=NEW.visitor_id;
		END IF;
    END IF;
END//
DELIMITER ;




