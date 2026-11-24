-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema plataforma_servicos
-- -----------------------------------------------------

-- -----------------------------------------------------
-- Schema plataforma_servicos
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `plataforma_servicos` ;
USE `plataforma_servicos` ;

-- -----------------------------------------------------
-- Table `plataforma_servicos`.`clientes`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `plataforma_servicos`.`clientes` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `nome` VARCHAR(100) NOT NULL,
  `email` VARCHAR(120) NOT NULL,
  `senha_hash` VARCHAR(255) NOT NULL,
  `contato` VARCHAR(20) NOT NULL,
  `endereco` VARCHAR(200) NULL,
  `cpf` VARCHAR(11) NOT NULL,
  `data_cadastro` DATETIME NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `email_UNIQUE` (`email` ASC) VISIBLE,
  UNIQUE INDEX `senha_hash_UNIQUE` (`senha_hash` ASC) VISIBLE,
  UNIQUE INDEX `contato_UNIQUE` (`contato` ASC) VISIBLE,
  UNIQUE INDEX `cpf_UNIQUE` (`cpf` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `plataforma_servicos`.`prestadores`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `plataforma_servicos`.`prestadores` (
  `id` INT NOT NULL,
  `nome` VARCHAR(100) NOT NULL,
  `email` VARCHAR(120) NOT NULL,
  `senha_hash` VARCHAR(255) NOT NULL,
  `contato` VARCHAR(20) NOT NULL,
  `endereco` VARCHAR(200) NULL,
  `cpf` VARCHAR(11) NOT NULL,
  `especialidade` VARCHAR(80) NOT NULL,
  `disponibilidade` VARCHAR(100) NOT NULL,
  `descricao_profissional` LONGTEXT NOT NULL,
  `data_cadastro` DATETIME NULL DEFAULT CURRENT_TIMESTAMP,
  `bairro` VARCHAR(80) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `id_UNIQUE` (`id` ASC) VISIBLE,
  UNIQUE INDEX `email_UNIQUE` (`email` ASC) VISIBLE,
  UNIQUE INDEX `senha_hash_UNIQUE` (`senha_hash` ASC) VISIBLE,
  UNIQUE INDEX `contato_UNIQUE` (`contato` ASC) VISIBLE,
  UNIQUE INDEX `cpf_UNIQUE` (`cpf` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `plataforma_servicos`.`servicos`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `plataforma_servicos`.`servicos` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `nome` VARCHAR(100) NOT NULL,
  `endereco` VARCHAR(200) NOT NULL,
  `descricao` MEDIUMTEXT NOT NULL,
  `data_inicial` DATE NOT NULL,
  `data_final` DATE NOT NULL,
  `status` VARCHAR(255) GENERATED ALWAYS AS ('PENDENTE') VIRTUAL,
  `cliente_id` INT NOT NULL,
  `prestador_id` INT NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `id_UNIQUE` (`id` ASC) VISIBLE,
  INDEX `fk_servicos_clientes_idx` (`cliente_id` ASC) VISIBLE,
  INDEX `fk_servicos_prestadores1_idx` (`prestador_id` ASC) VISIBLE,
  CONSTRAINT `fk_servicos_clientes`
    FOREIGN KEY (`cliente_id`)
    REFERENCES `plataforma_servicos`.`clientes` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `fk_servicos_prestadores1`
    FOREIGN KEY (`prestador_id`)
    REFERENCES `plataforma_servicos`.`prestadores` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `plataforma_servicos`.`avaliacoes`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `plataforma_servicos`.`avaliacoes` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `nota` INT NOT NULL,
  `descricao` MEDIUMTEXT NULL,
  `servico_id` INT NOT NULL,
  `cliente_id` INT NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `id_UNIQUE` (`id` ASC) VISIBLE,
  UNIQUE INDEX `fk_avaliacoes_servicos1_idx` (`servico_id` ASC) VISIBLE,
  INDEX `fk_avaliacoes_clientes1_idx` (`cliente_id` ASC) VISIBLE,
  CONSTRAINT `fk_avaliacoes_servicos1`
    FOREIGN KEY (`servico_id`)
    REFERENCES `plataforma_servicos`.`servicos` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `fk_avaliacoes_clientes1`
    FOREIGN KEY (`cliente_id`)
    REFERENCES `plataforma_servicos`.`clientes` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `plataforma_servicos`.`portfolios`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `plataforma_servicos`.`portfolios` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `descricao_trabalho` MEDIUMTEXT NOT NULL,
  `data_realizacao` DATE NOT NULL,
  `prestador_id` INT NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `id_UNIQUE` (`id` ASC) VISIBLE,
  UNIQUE INDEX `fk_portfolios_prestadores1_idx` (`prestador_id` ASC) VISIBLE,
  CONSTRAINT `fk_portfolios_prestadores1`
    FOREIGN KEY (`prestador_id`)
    REFERENCES `plataforma_servicos`.`prestadores` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `plataforma_servicos`.`fotos`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `plataforma_servicos`.`fotos` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `url_arquivo` VARCHAR(255) NOT NULL,
  `data` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `descricao` VARCHAR(200) NULL,
  `portfolio_id` INT NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `id_UNIQUE` (`id` ASC) VISIBLE,
  INDEX `fk_fotos_portfolios1_idx` (`portfolio_id` ASC) VISIBLE,
  CONSTRAINT `fk_fotos_portfolios1`
    FOREIGN KEY (`portfolio_id`)
    REFERENCES `plataforma_servicos`.`portfolios` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;
