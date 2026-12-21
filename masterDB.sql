-- DROP DATABASE master_building;
CREATE DATABASE master_building CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
use master_building;
-- drop USER 'master_building_user'@'localhost';
CREATE USER 'master_building_user'@'localhost' IDENTIFIED BY 'Informatico_12';
GRANT ALL PRIVILEGES ON master_building.* TO 'master_building_user'@'localhost';
FLUSH PRIVILEGES;


-- DROP DATABASE buildin_JAT;
CREATE DATABASE building_jat CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
use builging_jat;
-- drop USER 'salve_building_user'@'localhost';
CREATE USER 'salve_building_user'@'localhost' IDENTIFIED BY 'Informatico_12';
GRANT ALL PRIVILEGES ON building_jat.* TO 'salve_building_user'@'localhost';
FLUSH PRIVILEGES;
use building_jat;



-- DROP DATABASE buildin_JAT;
CREATE DATABASE parking_residential_jat CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
use parking_residential_jat;
-- drop USER 'salve_building_user'@'localhost';
CREATE USER 'salve_building_user'@'localhost' IDENTIFIED BY 'Informatico_12';
GRANT ALL PRIVILEGES ON parking_residential_jat.* TO 'salve_building_user'@'localhost';
FLUSH PRIVILEGES;


SELECT user, host, plugin
FROM mysql.user;




SHOW STATUS LIKE 'Threads_connected'; -- 'Threads_connected', '24'
SHOW STATUS LIKE 'Threads_running'; -- 'Threads_running', '2'
SHOW STATUS LIKE 'Max_used_connections'; -- 'Max_used_connections', '152'
SHOW VARIABLES LIKE 'max_connections'; -- 'max_connections', '151'
SHOW FULL PROCESSLIST; 



DROP TRIGGER IF EXISTS TG_updateVisitorStatus;
DELIMITER //
CREATE TRIGGER TG_updateVisitorStatus
AFTER INSERT ON visitor_check_in_out
FOR EACH ROW
BEGIN
	DECLARE inviteStatus varchar(20);
    
    SELECT status INTO inviteStatus FROM visitor WHERE id=NEW.visitor_id;
    -- Verifica se o convite não está em nenhum dos estados finais
    IF inviteStatus NOT IN ('Convite Expirado', 'Convite Cancelado', 'Visita Concluída') THEN
		IF NEW.status = 'Check-in' THEN
			UPDATE visitor 
			SET status='Esperando Check-Out', updated_at = NOW()
			WHERE id=NEW.visitor_id;
		ELSEIF NEW.status = 'Check-out' THEN
			UPDATE visitor 
			SET status='Visita Concluída', updated_at = NOW()
			WHERE id=NEW.visitor_id;
		END IF;
    END IF;
END//
DELIMITER ;


DROP PROCEDURE IF EXISTS SP_updateClientMemberStatus;
DELIMITER //
CREATE PROCEDURE SP_updateClientMemberStatus()
BEGIN
	-- Atualiza a tabela client diretamente usando JOIN
    UPDATE client c
    INNER JOIN historic h ON c.id = h.client_id
    SET 
        c.status = 0, 
        c.description = CONCAT('# Cliente desactivo por fim de contrato # ', COALESCE(c.description, '')),
        c.updated_at = NOW()
    WHERE h.final_date <= CURDATE();

    -- Atualiza a tabela member diretamente usando JOIN
    UPDATE `member` m
    INNER JOIN historic h ON m.client_id = h.client_id
    SET
		m.status = 0,
        m.description = CONCAT('# Membro desactivo por fim de contrato do anfitrião # ',COALESCE(m.description, '')),
        m.updated_at = NOW()
    WHERE h.final_date <= CURDATE();
END//
DELIMITER ;

DROP EVENT IF EXISTS EV_Call_SP_updateClientMemberStatus;
CREATE EVENT EV_Call_SP_updateClientMemberStatus
	ON SCHEDULE EVERY 1 DAY
	DO
		call SP_updateClientMemberStatus();



DROP PROCEDURE IF EXISTS SP_updateExpiredInvitation;
DELIMITER //
CREATE PROCEDURE SP_updateExpiredInvitation()
BEGIN
    UPDATE visitor v
    SET v.status = 'Convite Expirado', v.updated_at = NOW()
    WHERE v.status NOT IN ('Visita Concluída', 'Esperando Check-Out', 'Convite Expirado')
      AND TIMESTAMP(v.visitor_date, v.visitor_time) <= NOW();
END//
DELIMITER ;

DROP EVENT IF EXISTS EV_Call_SP_updateClientMemberStatus;
CREATE EVENT EV_Call_SP_updateExpiredInvitation
	ON SCHEDULE EVERY 1 DAY
	DO
		call SP_updateExpiredInvitation();


call SP_updateExpiredInvitation();



