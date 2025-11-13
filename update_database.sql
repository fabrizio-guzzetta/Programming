-- Script per aggiungere le tabelle mancanti al database

-- Tabella per i file caricati dagli utenti
CREATE TABLE IF NOT EXISTS `files_db` (
  `id` int NOT NULL AUTO_INCREMENT,
  `utente_id` int NOT NULL,
  `filename` varchar(255) NOT NULL,
  `filepath` varchar(500) NOT NULL,
  `upload_date` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `utente_id` (`utente_id`),
  CONSTRAINT `files_db_ibfk_1` FOREIGN KEY (`utente_id`) REFERENCES `users_db` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Tabella per gli appunti
CREATE TABLE IF NOT EXISTS `appunti_db` (
  `id` int NOT NULL AUTO_INCREMENT,
  `utente_id` int NOT NULL,
  `titolo` varchar(200) NOT NULL,
  `contenuto` text,
  `data_creazione` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `data_modifica` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `utente_id` (`utente_id`),
  CONSTRAINT `appunti_db_ibfk_1` FOREIGN KEY (`utente_id`) REFERENCES `users_db` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Tabella per le job applications
CREATE TABLE IF NOT EXISTS `job_applications_db` (
  `id` int NOT NULL AUTO_INCREMENT,
  `utente_id` int NOT NULL,
  `azienda` varchar(200) NOT NULL,
  `posizione` varchar(200) NOT NULL,
  `stato` enum('INVIATA','IN_ATTESA','COLLOQUIO','RIFIUTATA','ACCETTATA') DEFAULT 'INVIATA',
  `note` text,
  `data_invio` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `utente_id` (`utente_id`),
  CONSTRAINT `job_applications_db_ibfk_1` FOREIGN KEY (`utente_id`) REFERENCES `users_db` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Tabella per le valutazioni
CREATE TABLE IF NOT EXISTS `valutazioni_db` (
  `id` int NOT NULL AUTO_INCREMENT,
  `iscrizione_id` int NOT NULL,
  `titolo` varchar(200) NOT NULL,
  `voto` decimal(5,2) NOT NULL,
  `data_valutazione` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `note` text,
  PRIMARY KEY (`id`),
  KEY `iscrizione_id` (`iscrizione_id`),
  CONSTRAINT `valutazioni_db_ibfk_1` FOREIGN KEY (`iscrizione_id`) REFERENCES `iscrizioni_db` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Tabella per i pagamenti
CREATE TABLE IF NOT EXISTS `pagamenti_db` (
  `id` int NOT NULL AUTO_INCREMENT,
  `utente_id` int NOT NULL,
  `corso_id` int NOT NULL,
  `importo` decimal(10,2) NOT NULL,
  `stato` enum('PENDENTE','COMPLETATO','RIMBORSATO','ANNULLATO') DEFAULT 'PENDENTE',
  `metodo_pagamento` varchar(50),
  `data_pagamento` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `utente_id` (`utente_id`),
  KEY `corso_id` (`corso_id`),
  CONSTRAINT `pagamenti_db_ibfk_1` FOREIGN KEY (`utente_id`) REFERENCES `users_db` (`id`) ON DELETE CASCADE,
  CONSTRAINT `pagamenti_db_ibfk_2` FOREIGN KEY (`corso_id`) REFERENCES `courses_db` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Tabella per i messaggi/chat
CREATE TABLE IF NOT EXISTS `messaggi_db` (
  `id` int NOT NULL AUTO_INCREMENT,
  `mittente_id` int NOT NULL,
  `destinatario_id` int NOT NULL,
  `messaggio` text NOT NULL,
  `letto` tinyint(1) DEFAULT '0',
  `data_invio` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `mittente_id` (`mittente_id`),
  KEY `destinatario_id` (`destinatario_id`),
  CONSTRAINT `messaggi_db_ibfk_1` FOREIGN KEY (`mittente_id`) REFERENCES `users_db` (`id`) ON DELETE CASCADE,
  CONSTRAINT `messaggi_db_ibfk_2` FOREIGN KEY (`destinatario_id`) REFERENCES `users_db` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
