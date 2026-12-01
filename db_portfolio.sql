 -- ============================================================
--  DATABASE : db_portfolio
--  PROJETU  : Website Portofóliu Pessoál (Python Django + MySQL)
--  Versaun  : MySQL 5.7+ / MariaDB 10.4+ (XAMPP)
--
--  ATENSAUN: file ne'e HAMOOS no kria fali database db_portfolio.
--  Utiliza: phpMyAdmin > Import, ka CMD:
--     C:\xampp\mysql\bin\mysql.exe -u root < db_portfolio.sql
--  Depois lao iha folder projetu:
--     python manage.py migrate --fake-initial
--     python manage.py setup_admin
--  (migrate kria tabela sistema Django: auth_user, sessions, admin log.
--   setup_admin kria user admin ho password ne'ebé bele troka.)
-- ============================================================

DROP DATABASE IF EXISTS db_portfolio;
CREATE DATABASE db_portfolio
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
USE db_portfolio;

SET NAMES utf8mb4;

-- ---------- 1. Profile ----------
CREATE TABLE portfolio_profile (
  id                BIGINT NOT NULL AUTO_INCREMENT,
  full_name         VARCHAR(120) NOT NULL,   -- naran kompletu
  title             VARCHAR(120) NOT NULL,   -- títulu / profisaun
  photo             VARCHAR(100) NOT NULL,   -- fotografia perfil (path iha media/)
  short_intro       LONGTEXT NOT NULL,       -- introdusaun badak
  biography         LONGTEXT NOT NULL,
  birth_date        DATE NULL,               -- opsionál
  place_of_birth    VARCHAR(120) NOT NULL,
  email             VARCHAR(254) NOT NULL,
  phone             VARCHAR(30) NOT NULL,
  about_description LONGTEXT NOT NULL,
  github_url        VARCHAR(200) NOT NULL,
  linkedin_url      VARCHAR(200) NOT NULL,
  cv                VARCHAR(100) NOT NULL,   -- file CV (PDF)
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ---------- 2. Education ----------
CREATE TABLE portfolio_education (
  id           BIGINT NOT NULL AUTO_INCREMENT,
  institution  VARCHAR(150) NOT NULL,
  level        VARCHAR(100) NOT NULL,
  start_year   SMALLINT UNSIGNED NOT NULL,
  end_year     SMALLINT UNSIGNED NULL,       -- NULL = seidauk remata
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ---------- 3. Skill ----------
CREATE TABLE portfolio_skill (
  id     BIGINT NOT NULL AUTO_INCREMENT,
  name   VARCHAR(60) NOT NULL,
  level  SMALLINT UNSIGNED NOT NULL,         -- 0 to 100
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ---------- 4. Project ----------
CREATE TABLE portfolio_project (
  id            BIGINT NOT NULL AUTO_INCREMENT,
  title         VARCHAR(150) NOT NULL,
  description   LONGTEXT NOT NULL,
  image         VARCHAR(100) NOT NULL,
  technologies  VARCHAR(200) NOT NULL,       -- fahe ho vírgula
  link          VARCHAR(200) NOT NULL,
  created_at    DATETIME(6) NOT NULL,
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ---------- 5. Experience (opsionál) ----------
CREATE TABLE portfolio_experience (
  id            BIGINT NOT NULL AUTO_INCREMENT,
  organization  VARCHAR(150) NOT NULL,
  position      VARCHAR(120) NOT NULL,
  start_date    DATE NOT NULL,
  end_date      DATE NULL,
  description   LONGTEXT NOT NULL,
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ---------- 6. ContactMessage ----------
CREATE TABLE portfolio_contactmessage (
  id          BIGINT NOT NULL AUTO_INCREMENT,
  name        VARCHAR(100) NOT NULL,
  email       VARCHAR(254) NOT NULL,
  subject     VARCHAR(150) NOT NULL,
  message     LONGTEXT NOT NULL,
  created_at  DATETIME(6) NOT NULL,
  is_read     TINYINT(1) NOT NULL DEFAULT 0,
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================
--  DADUS EZEMPLU  (troka iha Django Admin)
-- ============================================================
INSERT INTO portfolio_profile
 (full_name, title, photo, short_intro, biography, birth_date, place_of_birth,
  email, phone, about_description, github_url, linkedin_url, cv)
VALUES
 ('Naran Kompletu Ita-nia', 'Web Developer', 'profile/foto_perfil.jpg',
  'Hau dezenvolve website ho Python no Django. Hau gosta halo sistema ne''ebé simples, lais no fasil atu uza.',
  'Hau estudante teknolojia informasaun ne''ebé interesadu iha dezenvolvimentu web. Hau aprende no pratika Python, Django, HTML, CSS, JavaScript no MySQL liuhusi projetu reál.',
  '2002-01-01', 'Dili, Timor-Leste', 'email@ezemplu.com', '+670 7700 0000',
  'Hau gosta aprende buat foun, servisu iha ekipa no rezolve problema ho kódigu. Objetivu hau nian: sai programadór profisionál.',
  'https://github.com/', 'https://www.linkedin.com/', '');

INSERT INTO portfolio_education (institution, level, start_year, end_year) VALUES
 ('Universidade Nasionál', 'Licenciatura Informatika', 2022, NULL),
 ('Eskola Sekundária', 'Ensinu Sekundáriu Jerál', 2019, 2022);

INSERT INTO portfolio_skill (name, level) VALUES
 ('Python', 80), ('Django', 75), ('HTML', 90), ('CSS', 80),
 ('JavaScript', 65), ('MySQL', 75), ('PHP', 60);

INSERT INTO portfolio_project (title, description, image, technologies, link, created_at) VALUES
 ('Sistema Jestaun Estudante',
  'Aplikasaun web atu rejistu estudante, nota no horáriu ho login administradór.',
  '', 'Python, Django, MySQL, Bootstrap', 'https://github.com/', '2026-11-29 00:00:00.000000'),
 ('Website Portofóliu Pessoál',
  'Website ida ne''ebé aprezenta perfil, edukasaun, abilidade no projetu, ho formuláriu kontaktu.',
  '', 'Django, HTML, CSS, JavaScript', '', '2026-11-29 00:00:01.000000');

INSERT INTO portfolio_experience (organization, position, start_date, end_date, description) VALUES
 ('Estájiu Ministériu / Empresa', 'Estajiáriu IT', '2025-06-01', '2025-08-31',
  'Apoia manutensaun komputadór no dezenvolve pájina web ba instituisaun.');
