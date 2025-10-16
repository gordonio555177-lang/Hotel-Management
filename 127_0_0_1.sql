-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Oct 16, 2025 at 05:39 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `hotel_reservation_system`
--
CREATE DATABASE IF NOT EXISTS `hotel_reservation_system` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE `hotel_reservation_system`;

-- --------------------------------------------------------

--
-- Table structure for table `admins`
--

CREATE TABLE `admins` (
  `id` int(11) NOT NULL,
  `username` varchar(50) DEFAULT NULL,
  `password` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `admins`
--

INSERT INTO `admins` (`id`, `username`, `password`) VALUES
(1, 'Gerude', '123qwe');

-- --------------------------------------------------------

--
-- Table structure for table `bookings`
--

CREATE TABLE `bookings` (
  `id` int(11) NOT NULL,
  `username` varchar(50) DEFAULT NULL,
  `hotel_name` varchar(100) DEFAULT NULL,
  `user_id` int(11) NOT NULL,
  `guests` int(11) DEFAULT NULL,
  `nights` int(11) DEFAULT NULL,
  `checkin_date` varchar(20) DEFAULT NULL,
  `checkin_time` varchar(10) DEFAULT NULL,
  `checkout_date` varchar(20) DEFAULT NULL,
  `checkout_time` varchar(10) DEFAULT NULL,
  `payment_method` varchar(50) DEFAULT NULL,
  `total_price` float DEFAULT NULL,
  `booking_date` varchar(20) DEFAULT NULL,
  `status` varchar(50) DEFAULT 'Pending',
  `guest_name` varchar(255) DEFAULT NULL,
  `receipt_code` varchar(20) DEFAULT NULL,
  `services` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `bookings`
--

INSERT INTO `bookings` (`id`, `username`, `hotel_name`, `user_id`, `guests`, `nights`, `checkin_date`, `checkin_time`, `checkout_date`, `checkout_time`, `payment_method`, `total_price`, `booking_date`, `status`, `guest_name`, `receipt_code`, `services`) VALUES
(1, 'gerude', 'Park Inn by Radisson Davao', 0, 2, 9, '10/9/25', '9 PM', '10/10/25', '6 AM', 'Gcash', 1650, '2025-10-06', 'Cancelled', NULL, NULL, NULL),
(18, 'yud', 'Seda Abreeza Hotel', 0, 2, 0, '2025-10-12', '8 PM', '2025-10-13', '7 AM', 'Cash on Arrival', 2016.67, '2025-10-12', 'Cancelled', NULL, NULL, NULL),
(19, 'gin', 'Waterfront Insular Hotel Davao', 0, 2, 1, '2025-10-12', '8 PM', '2025-10-13', '8 AM', 'Credit Card', 2200, '2025-10-12', 'Checked-In', 'shenti orodnio', NULL, NULL),
(20, 'delon', 'New World Manila Bay Hotel', 0, 2, 7, '2025-10-12', '8 AM', '2025-10-12', '3 PM', 'Cash on Arrival', 3080, '2025-10-12', 'Done Payment', 'charles ordonio', NULL, NULL),
(21, 'yudd', 'Seda Abreeza Hotel', 0, 2, 6, '2025-10-13', '9 AM', '2025-10-13', '3 PM', 'Cash on Arrival', 2640, '2025-10-13', 'Checked-In', 'yud ordonio', NULL, NULL),
(22, 'mead', 'Waterfront Cebu City Hotel', 0, 2, 0, '2025-10-13', '10 PM', '2025-10-14', '8 AM', 'Gcash', 1833.33, '2025-10-13', 'Checked-In', 'mead mead', NULL, NULL),
(23, 'mead', 'Sofitel Philippine Plaza Manila', 0, 2, 0, '2025-10-13', '8 PM', '2025-10-14', '7 AM', 'Cash on Arrival', 2016.67, '2025-10-13', 'Pending', 'mead ordonio', NULL, NULL),
(24, 'mead', 'dusit Davao', 0, 2, 4, '2025-10-13', '9 AM', '2025-10-13', '1 PM', 'Cash on Arrival', 1760, '2025-10-13', 'Pending', 'medusa ordonio', NULL, NULL),
(25, 'mead', 'The Ritz Hotel at Garden Oases', 0, 1, 1, '2025-10-13', '12 AM', '2025-10-13', '12 PM', 'Cash on Arrival', 1100, '2025-10-13', 'Pending', 'yuds oasdoas', NULL, NULL),
(26, 'tanduay', 'Seda Abreeza Hotel', 0, 2, 0, '2025-10-14', '8 PM', '2025-10-15', '7 AM', 'Credit Card', 2016.67, '2025-10-14', 'Done Payment', 'Christian Macay', NULL, NULL),
(27, 'tanduay', 'Waterfront Insular Hotel Davao', 0, 2, 0, '2025-10-14', '10 PM', '2025-10-15', '8 AM', 'Cash on Arrival', 1833.33, '2025-10-14', 'Pending', 'yogurt zago', NULL, NULL),
(28, 'gin', 'Seda Abreeza Hotel', 0, 2, 1, '2025-10-14', NULL, '2025-10-15', NULL, 'Cash on Arrival', 4400, '2025-10-14', 'Pending', 'Gerude Mead Ordonio', NULL, NULL),
(29, 'gin', 'Bai Hotel Cebu', 0, 2, 1, '2025-10-14', NULL, '2025-10-15', NULL, 'GCash', 4400, '2025-10-14', 'Pending', 'shenti ordonio', NULL, NULL),
(30, 'gin', 'Seda Abreeza Hotel', 0, 2, 1, '2025-10-14', NULL, '2025-10-15', NULL, 'Cash on Arrival', 4400, '2025-10-14', 'Pending', 'Gerude Ordonio', NULL, NULL),
(31, 'gin', 'Seda Abreeza Hotel', 0, 2, 1, '2025-10-14', NULL, '2025-10-15', NULL, 'Cash on Arrival', 4400, '2025-10-14', 'Pending', 'Gerude Mead Ordonio', NULL, NULL),
(32, 'gin', 'dusit Davao', 0, 1, 1, '2025-10-14', NULL, '2025-10-15', NULL, 'Cash on Arrival', 2200, '2025-10-14', 'Refunded', 'test', NULL, NULL),
(33, 'gin', 'Seda Abreeza Hotel', 0, 1, 1, '2025-10-14', NULL, '2025-10-15', NULL, 'Credit Card', 2200, '2025-10-14', 'Done Payment', 'gerude', NULL, NULL),
(34, 'gin', 'Seda Abreeza Hotel', 0, 1, 1, '2025-10-16', '14:00:00', '2025-10-17', '12:00:00', 'Cash on Arrival', 5544, '2025-10-16', 'Pending', 'gerude', 'RC20251016A3C81B', '');

-- --------------------------------------------------------

--
-- Table structure for table `facility_access`
--

CREATE TABLE `facility_access` (
  `id` int(11) NOT NULL,
  `username` varchar(50) DEFAULT NULL,
  `facility_name` varchar(100) DEFAULT NULL,
  `access_date` date DEFAULT NULL,
  `access_time` time DEFAULT NULL,
  `status` varchar(50) DEFAULT 'Active'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `guest`
--

CREATE TABLE `guest` (
  `id` int(11) NOT NULL,
  `booking_id` int(11) DEFAULT NULL,
  `full_name` varchar(100) DEFAULT NULL,
  `contact_number` varchar(30) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `address` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `guest`
--

INSERT INTO `guest` (`id`, `booking_id`, `full_name`, `contact_number`, `email`, `address`) VALUES
(1, NULL, 'Gerude Ordonio', '09610336427', 'gerudeordonio@gmail.com', 'Banaybanay, Davao Oriental'),
(4, NULL, 'Gerude Watapampa', '09610336427', 'gerudeordonio@gmail.com', 'Banaybanay, Davao Oriental'),
(5, NULL, 'shentii ordonio', '09610336427', 'shentii@gmail.com', 'Banaybanay, Davao Oriental'),
(6, NULL, 'asdasdsadasd', '234567898765', 'asdfdgfhgfh@gmail.com', 'banaybanay'),
(7, NULL, 'shneti Ordonio', '09610336427', 'shenti@gmail.com', 'Banaybanay'),
(8, NULL, 'shenti Ordonio', '099610336427', 'gerudeordonio@gmail.com', 'Banaybanay'),
(9, NULL, 'shenti ordonio', '09610336427', 'shenti@gmail.com', 'banaybanay'),
(10, NULL, 'shenti ordonio', '09510336427', 'shenti@gmail.com', 'banaybanay'),
(11, NULL, 'shenti orodnio', '09610336427', 'shenti@gmail.com', 'banaybanay'),
(12, NULL, 'charles ordonio', '09268836821', 'charles@gmail.com', 'banaybanay'),
(13, NULL, 'yud ordonio', '09987654341', 'yud@gmail.com', 'davao city'),
(14, NULL, 'mead mead', '09876456772', 'yud@gmail.com', 'banaybanay'),
(15, NULL, 'yuders ordonio', '09679763224', 'mead@gmail.com', 'banaybanay'),
(16, NULL, 'mead orodnio', '09627153726', 'mead@gmail.com', 'banaybanay'),
(17, NULL, 'mead ordonio', '09262835172', 'mead@gmail.com', 'banaybanay'),
(18, NULL, 'medusa ordonio', '09926482638', 'medusa@gmail.com', 'banaybanay'),
(19, NULL, 'yuds oasdoas', '091272672212', 'yuasyd@gmail.com', 'davao'),
(20, NULL, 'Christian Macay', '0992483644', 'macay@gmail.com', 'davao city'),
(21, NULL, 'yogurt zago', '09263716226', 'zago@gmail.com', 'davao city');

-- --------------------------------------------------------

--
-- Table structure for table `log`
--

CREATE TABLE `log` (
  `id` int(11) NOT NULL,
  `admin_id` int(11) NOT NULL,
  `username` varchar(50) DEFAULT NULL,
  `action` varchar(255) DEFAULT NULL,
  `log_time` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `log`
--

INSERT INTO `log` (`id`, `admin_id`, `username`, `action`, `log_time`) VALUES
(1, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-08 16:48:23'),
(2, 0, 'gerude', 'User logged in', '2025-10-08 16:48:47'),
(3, 0, 'gerude', 'Made booking at Seda Abreeza Hotel', '2025-10-08 16:49:38'),
(4, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-08 17:22:37'),
(5, 0, 'gin', 'Registered account', '2025-10-08 17:23:36'),
(6, 0, 'gin', 'User logged in', '2025-10-08 17:23:42'),
(7, 0, 'gin', 'Made booking at Seda Abreeza Hotel', '2025-10-08 17:24:20'),
(8, 0, 'gin', 'Made booking at Seda Abreeza Hotel', '2025-10-08 17:24:27'),
(9, 0, 'gin', 'User logged in', '2025-10-08 17:28:05'),
(10, 0, 'test2', 'Registered account', '2025-10-08 17:59:51'),
(11, 0, 'test2', 'User logged in', '2025-10-08 17:59:57'),
(12, 0, 'test2', 'Made booking at Quest Hotel & Conference Center', '2025-10-08 18:01:56'),
(13, 0, 'papi', 'Registered account', '2025-10-08 18:36:47'),
(14, 0, 'papi', 'User logged in', '2025-10-08 18:36:56'),
(15, 0, 'papi', 'User logged in', '2025-10-08 18:38:25'),
(16, 0, 'papi', 'User logged in', '2025-10-08 18:39:16'),
(17, 0, 'papi', 'User logged in', '2025-10-08 18:40:05'),
(18, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-08 18:43:32'),
(19, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-08 20:04:59'),
(20, 0, 'gin', 'User logged in', '2025-10-08 20:05:16'),
(21, 0, 'gin', 'User logged in', '2025-10-08 20:15:12'),
(22, 0, 'gin', 'User logged in', '2025-10-08 20:16:13'),
(23, 0, 'gin', 'User logged in', '2025-10-08 20:17:55'),
(24, 0, 'gin', 'User logged in', '2025-10-08 20:18:58'),
(25, 0, 'gin', 'User logged in', '2025-10-08 20:28:26'),
(26, 0, 'gin ', 'User logged in', '2025-10-08 20:29:41'),
(27, 0, 'gin', 'User logged in', '2025-10-08 20:31:49'),
(28, 0, 'gin', 'Made booking at Seda Abreeza Hotel', '2025-10-08 20:32:28'),
(29, 0, 'gin', 'User logged in', '2025-10-09 12:55:15'),
(30, 0, 'gin', 'Made booking at Seda Abreeza Hotel', '2025-10-09 12:56:35'),
(31, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-09 12:58:59'),
(32, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-09 14:02:31'),
(33, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-09 20:12:40'),
(34, 0, 'gin', 'User logged in', '2025-10-10 01:41:39'),
(35, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-10 01:42:31'),
(36, 0, 'papii', 'Registered account', '2025-10-10 01:43:04'),
(37, 0, 'papii', 'User logged in', '2025-10-10 01:43:11'),
(38, 0, 'papii', 'Added guest Gerude Ordonio', '2025-10-10 01:44:40'),
(39, 0, 'papii', 'Made booking at Seda Abreeza Hotel', '2025-10-10 01:44:45'),
(40, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-10 02:23:30'),
(41, 0, 'gin', 'User logged in', '2025-10-10 02:24:04'),
(42, 0, 'gin', 'Added guest yudd', '2025-10-10 02:24:39'),
(43, 0, 'gin', 'Made booking at Seda Abreeza Hotel', '2025-10-10 02:24:41'),
(44, 0, 'pop', 'Registered account', '2025-10-10 02:35:28'),
(45, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-10 02:39:41'),
(46, 0, 'gin', 'User logged in', '2025-10-10 02:39:53'),
(47, 0, 'gin', 'User logged in', '2025-10-10 02:44:06'),
(48, 0, 'gin', 'Added guest Gerude', '2025-10-10 02:44:49'),
(49, 0, 'gin', 'Made booking at dusit Davao', '2025-10-10 02:44:57'),
(50, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-10 02:45:44'),
(51, 0, 'gin', 'User logged in', '2025-10-10 03:01:35'),
(52, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-12 21:18:25'),
(53, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-12 21:31:01'),
(54, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-12 21:50:54'),
(55, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-12 22:02:16'),
(56, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-12 22:09:30'),
(57, 0, 'Gerude', 'Admin logged in', '2025-10-12 22:15:26'),
(58, 0, 'Gerude', 'Admin logged in', '2025-10-12 22:16:03'),
(59, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-12 22:16:21'),
(60, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-12 22:32:23'),
(61, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-12 22:33:38'),
(62, 0, 'yud', 'Registered account', '2025-10-12 22:36:47'),
(63, 0, 'yud', 'User logged in', '2025-10-12 22:36:53'),
(64, 0, 'yud', 'Added guest Gerude Watapampa', '2025-10-12 22:37:59'),
(65, 0, 'yud', 'Made booking at Seda Abreeza Hotel', '2025-10-12 22:38:04'),
(66, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-12 22:38:42'),
(67, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-12 23:16:19'),
(68, 0, 'admin', 'Changed booking 18 to Checked-Out', '2025-10-12 23:17:00'),
(69, 0, 'yud', 'User logged in', '2025-10-12 23:17:18'),
(70, 0, 'gin', 'Registered account', '2025-10-12 23:17:42'),
(71, 0, 'gin', 'User logged in', '2025-10-12 23:17:48'),
(72, 0, 'gin', 'Added guest shentii ordonio', '2025-10-12 23:19:02'),
(73, 0, 'gin', 'Added guest asdasdsadasd', '2025-10-12 23:19:34'),
(74, 0, 'gin', 'User logged in', '2025-10-12 23:20:32'),
(75, 0, 'gin', 'Added guest shneti Ordonio', '2025-10-12 23:21:23'),
(76, 0, 'gin', 'User logged in', '2025-10-12 23:24:58'),
(77, 0, 'gin', 'Added guest shenti Ordonio', '2025-10-12 23:25:46'),
(78, 0, 'gin', 'User logged in', '2025-10-12 23:28:45'),
(79, 0, 'gin', 'Added guest shenti ordonio', '2025-10-12 23:29:14'),
(80, 0, 'gin', 'User logged in', '2025-10-12 23:31:56'),
(81, 0, 'gin', 'Added guest shenti ordonio', '2025-10-12 23:32:34'),
(82, 0, 'gin', 'User logged in', '2025-10-12 23:40:51'),
(83, 0, 'gin', 'Added guest shenti orodnio', '2025-10-12 23:41:37'),
(84, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-12 23:42:39'),
(85, 0, 'admin', 'Changed booking 18 to Cancelled', '2025-10-12 23:43:10'),
(86, 0, 'admin', 'Changed booking 1 to Cancelled', '2025-10-12 23:43:18'),
(87, 0, 'admin', 'Changed booking 19 to Checked-In', '2025-10-12 23:43:48'),
(88, 0, 'delon', 'Registered account', '2025-10-12 23:47:41'),
(89, 0, 'delon', 'User logged in', '2025-10-12 23:47:46'),
(90, 0, 'delon', 'Added guest charles ordonio', '2025-10-12 23:48:50'),
(91, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-12 23:49:27'),
(92, 0, 'yudd', 'Registered account', '2025-10-13 13:00:43'),
(93, 0, 'yudd', 'User logged in', '2025-10-13 13:00:51'),
(94, 0, 'yudd', 'Added guest yud ordonio', '2025-10-13 13:02:08'),
(95, 0, 'yudd', 'User logged in', '2025-10-13 13:38:29'),
(96, 0, 'mead', 'Registered account', '2025-10-13 13:53:33'),
(97, 0, 'mead', 'User logged in', '2025-10-13 13:53:38'),
(98, 0, 'mead', 'User logged in', '2025-10-13 13:56:57'),
(99, 0, 'mead', 'User logged in', '2025-10-13 13:58:46'),
(100, 0, 'mead', 'Added guest mead mead', '2025-10-13 13:59:47'),
(101, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-13 14:00:12'),
(102, 0, 'admin', 'Changed booking 22 to Checked-In', '2025-10-13 14:00:32'),
(103, 0, 'admin', 'Changed booking 21 to Checked-In', '2025-10-13 14:00:37'),
(104, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-13 14:05:46'),
(105, 0, 'mead', 'User logged in', '2025-10-13 14:15:11'),
(106, 0, 'mead', 'Added guest yuders ordonio', '2025-10-13 14:16:26'),
(107, 0, 'mead', 'User logged in', '2025-10-13 14:18:38'),
(108, 0, 'mead', 'Added guest mead orodnio', '2025-10-13 14:19:16'),
(109, 0, 'mead', 'User logged in', '2025-10-13 14:22:13'),
(110, 0, 'mead', 'Added guest mead ordonio', '2025-10-13 14:22:47'),
(111, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-13 14:23:19'),
(112, 0, 'papi', 'Registered account', '2025-10-13 14:29:42'),
(113, 0, 'papi', 'User logged in', '2025-10-13 14:29:47'),
(114, 0, 'papi', 'User logged in', '2025-10-13 14:35:19'),
(115, 0, 'papi', 'User logged in', '2025-10-13 14:39:04'),
(116, 0, 'papi', 'User logged in', '2025-10-13 14:40:09'),
(117, 0, 'papi', 'User logged in', '2025-10-13 14:48:22'),
(118, 0, 'mead', 'User logged in', '2025-10-13 19:09:39'),
(119, 0, 'yud', 'User logged in', '2025-10-13 19:09:55'),
(120, 0, 'mead', 'User logged in', '2025-10-13 19:11:13'),
(121, 0, 'mead', 'User logged in', '2025-10-13 19:23:28'),
(122, 0, 'mead', 'User logged in', '2025-10-13 19:24:05'),
(123, 0, 'mead', 'Added guest medusa ordonio', '2025-10-13 19:25:10'),
(124, 0, 'mead', 'User logged in', '2025-10-13 19:50:40'),
(125, 0, 'mead', 'Added guest yuds oasdoas', '2025-10-13 19:51:13'),
(126, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-13 20:32:50'),
(127, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-14 10:53:20'),
(128, 0, 'tanduay', 'Registered account', '2025-10-14 10:54:53'),
(129, 0, 'tanduay', 'User logged in', '2025-10-14 10:55:02'),
(130, 0, 'tanduay', 'Added guest Christian Macay', '2025-10-14 10:56:28'),
(131, 0, 'tanduay', 'User logged in', '2025-10-14 11:12:16'),
(132, 0, 'tanduay', 'Added guest yogurt zago', '2025-10-14 11:13:26'),
(133, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-14 11:25:40'),
(134, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-14 14:02:38'),
(135, 0, 'Gerude', 'Admin logged in (via admin panel)', '2025-10-14 15:07:47'),
(136, 0, 'macay', 'Registered account', '2025-10-14 15:08:44'),
(137, 0, 'macay', 'User logged in', '2025-10-14 15:08:51'),
(138, 0, 'gin', 'User logged in', '2025-10-14 16:22:59'),
(139, 0, 'gin', 'User logged in', '2025-10-14 16:24:11'),
(140, 0, 'gin', 'User logged in', '2025-10-14 16:36:40'),
(141, 0, 'gin', 'User logged in', '2025-10-14 16:53:09'),
(142, 0, 'gin', 'User logged in', '2025-10-14 16:53:59'),
(143, 0, 'Gerude', 'Admin logged in', '2025-10-14 16:54:16'),
(144, 0, 'gin', 'User logged in', '2025-10-14 16:54:39'),
(145, 0, 'gin', 'User logged in', '2025-10-14 16:59:56'),
(146, 0, 'gin', 'User logged in', '2025-10-14 17:01:18'),
(147, 0, 'Gerude', 'Admin logged in', '2025-10-14 17:25:37'),
(148, 0, 'gin', 'User logged in', '2025-10-14 17:25:55'),
(149, 0, 'gin', 'User logged in', '2025-10-14 17:30:52'),
(150, 0, 'gin', 'User logged in', '2025-10-14 17:35:05'),
(151, 0, 'gin', 'User logged in', '2025-10-14 17:38:53'),
(152, 0, 'gin', 'User logged in', '2025-10-14 17:42:49'),
(153, 0, 'gin', 'User logged in', '2025-10-14 17:48:53'),
(154, 0, 'gin', 'User logged in', '2025-10-14 17:52:38');

-- --------------------------------------------------------

--
-- Table structure for table `service_requests`
--

CREATE TABLE `service_requests` (
  `id` int(11) NOT NULL,
  `username` varchar(50) DEFAULT NULL,
  `service_type` varchar(100) DEFAULT NULL,
  `request_time` datetime DEFAULT current_timestamp(),
  `status` varchar(50) DEFAULT 'Pending'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `transaction_details`
--

CREATE TABLE `transaction_details` (
  `id` int(11) NOT NULL,
  `booking_id` int(11) DEFAULT NULL,
  `payment_method` varchar(50) DEFAULT NULL,
  `transaction_date` datetime DEFAULT NULL,
  `amount` float DEFAULT NULL,
  `status` varchar(30) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `transaction_details`
--

INSERT INTO `transaction_details` (`id`, `booking_id`, `payment_method`, `transaction_date`, `amount`, `status`) VALUES
(2, NULL, 'Credit Card', '2025-10-08 17:24:20', 2016.67, 'completed'),
(4, NULL, 'Credit Card', '2025-10-08 18:01:56', 3520, 'completed'),
(5, NULL, 'Credit Card', '2025-10-08 20:32:28', 2200, 'completed'),
(10, 18, 'Cash on Arrival', '2025-10-12 22:38:04', 2016.67, 'completed');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(50) DEFAULT NULL,
  `password` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `password`) VALUES
(1, 'gerude', 'qwe'),
(10, 'yud', 'qwe'),
(11, 'gin', '123'),
(12, 'delon', 'asd'),
(13, 'yudd', 'qwe'),
(14, 'mead', 'qwe'),
(15, 'papi', 'qwe'),
(16, 'tanduay', 'qwe'),
(17, 'macay', 'macay');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admins`
--
ALTER TABLE `admins`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `bookings`
--
ALTER TABLE `bookings`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `receipt_code` (`receipt_code`);

--
-- Indexes for table `facility_access`
--
ALTER TABLE `facility_access`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `guest`
--
ALTER TABLE `guest`
  ADD PRIMARY KEY (`id`),
  ADD KEY `booking_id` (`booking_id`);

--
-- Indexes for table `log`
--
ALTER TABLE `log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `admin_id` (`admin_id`);

--
-- Indexes for table `service_requests`
--
ALTER TABLE `service_requests`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `transaction_details`
--
ALTER TABLE `transaction_details`
  ADD PRIMARY KEY (`id`),
  ADD KEY `booking_id` (`booking_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `admins`
--
ALTER TABLE `admins`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `bookings`
--
ALTER TABLE `bookings`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=35;

--
-- AUTO_INCREMENT for table `facility_access`
--
ALTER TABLE `facility_access`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `guest`
--
ALTER TABLE `guest`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=22;

--
-- AUTO_INCREMENT for table `log`
--
ALTER TABLE `log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=155;

--
-- AUTO_INCREMENT for table `service_requests`
--
ALTER TABLE `service_requests`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `transaction_details`
--
ALTER TABLE `transaction_details`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=19;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `guest`
--
ALTER TABLE `guest`
  ADD CONSTRAINT `guest_ibfk_1` FOREIGN KEY (`booking_id`) REFERENCES `bookings` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `transaction_details`
--
ALTER TABLE `transaction_details`
  ADD CONSTRAINT `transaction_details_ibfk_1` FOREIGN KEY (`booking_id`) REFERENCES `bookings` (`id`) ON DELETE CASCADE;
--
-- Database: `phpmyadmin`
--
CREATE DATABASE IF NOT EXISTS `phpmyadmin` DEFAULT CHARACTER SET utf8 COLLATE utf8_bin;
USE `phpmyadmin`;

-- --------------------------------------------------------

--
-- Table structure for table `pma__bookmark`
--

CREATE TABLE `pma__bookmark` (
  `id` int(10) UNSIGNED NOT NULL,
  `dbase` varchar(255) NOT NULL DEFAULT '',
  `user` varchar(255) NOT NULL DEFAULT '',
  `label` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL DEFAULT '',
  `query` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Bookmarks';

-- --------------------------------------------------------

--
-- Table structure for table `pma__central_columns`
--

CREATE TABLE `pma__central_columns` (
  `db_name` varchar(64) NOT NULL,
  `col_name` varchar(64) NOT NULL,
  `col_type` varchar(64) NOT NULL,
  `col_length` text DEFAULT NULL,
  `col_collation` varchar(64) NOT NULL,
  `col_isNull` tinyint(1) NOT NULL,
  `col_extra` varchar(255) DEFAULT '',
  `col_default` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Central list of columns';

-- --------------------------------------------------------

--
-- Table structure for table `pma__column_info`
--

CREATE TABLE `pma__column_info` (
  `id` int(5) UNSIGNED NOT NULL,
  `db_name` varchar(64) NOT NULL DEFAULT '',
  `table_name` varchar(64) NOT NULL DEFAULT '',
  `column_name` varchar(64) NOT NULL DEFAULT '',
  `comment` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL DEFAULT '',
  `mimetype` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL DEFAULT '',
  `transformation` varchar(255) NOT NULL DEFAULT '',
  `transformation_options` varchar(255) NOT NULL DEFAULT '',
  `input_transformation` varchar(255) NOT NULL DEFAULT '',
  `input_transformation_options` varchar(255) NOT NULL DEFAULT ''
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Column information for phpMyAdmin';

-- --------------------------------------------------------

--
-- Table structure for table `pma__designer_settings`
--

CREATE TABLE `pma__designer_settings` (
  `username` varchar(64) NOT NULL,
  `settings_data` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Settings related to Designer';

--
-- Dumping data for table `pma__designer_settings`
--

INSERT INTO `pma__designer_settings` (`username`, `settings_data`) VALUES
('root', '{\"snap_to_grid\":\"off\",\"angular_direct\":\"angular\",\"relation_lines\":\"true\",\"small_big_all\":\">\",\"full_screen\":\"off\"}');

-- --------------------------------------------------------

--
-- Table structure for table `pma__export_templates`
--

CREATE TABLE `pma__export_templates` (
  `id` int(5) UNSIGNED NOT NULL,
  `username` varchar(64) NOT NULL,
  `export_type` varchar(10) NOT NULL,
  `template_name` varchar(64) NOT NULL,
  `template_data` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Saved export templates';

-- --------------------------------------------------------

--
-- Table structure for table `pma__favorite`
--

CREATE TABLE `pma__favorite` (
  `username` varchar(64) NOT NULL,
  `tables` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Favorite tables';

-- --------------------------------------------------------

--
-- Table structure for table `pma__history`
--

CREATE TABLE `pma__history` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `username` varchar(64) NOT NULL DEFAULT '',
  `db` varchar(64) NOT NULL DEFAULT '',
  `table` varchar(64) NOT NULL DEFAULT '',
  `timevalue` timestamp NOT NULL DEFAULT current_timestamp(),
  `sqlquery` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='SQL history for phpMyAdmin';

-- --------------------------------------------------------

--
-- Table structure for table `pma__navigationhiding`
--

CREATE TABLE `pma__navigationhiding` (
  `username` varchar(64) NOT NULL,
  `item_name` varchar(64) NOT NULL,
  `item_type` varchar(64) NOT NULL,
  `db_name` varchar(64) NOT NULL,
  `table_name` varchar(64) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Hidden items of navigation tree';

-- --------------------------------------------------------

--
-- Table structure for table `pma__pdf_pages`
--

CREATE TABLE `pma__pdf_pages` (
  `db_name` varchar(64) NOT NULL DEFAULT '',
  `page_nr` int(10) UNSIGNED NOT NULL,
  `page_descr` varchar(50) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL DEFAULT ''
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='PDF relation pages for phpMyAdmin';

-- --------------------------------------------------------

--
-- Table structure for table `pma__recent`
--

CREATE TABLE `pma__recent` (
  `username` varchar(64) NOT NULL,
  `tables` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Recently accessed tables';

--
-- Dumping data for table `pma__recent`
--

INSERT INTO `pma__recent` (`username`, `tables`) VALUES
('root', '[{\"db\":\"hotel_reservation_system\",\"table\":\"users\"},{\"db\":\"hotel_reservation_system\",\"table\":\"service_requests\"},{\"db\":\"hotel_reservation_system\",\"table\":\"guest\"},{\"db\":\"hotel_reservation_system\",\"table\":\"bookings\"},{\"db\":\"hotel_reservation_system\",\"table\":\"admins\"},{\"db\":\"hotel_reservation_system\",\"table\":\"facility_access\"},{\"db\":\"hotel_reservation_system\",\"table\":\"transaction_details\"},{\"db\":\"hotel_reservation_system\",\"table\":\"log\"}]');

-- --------------------------------------------------------

--
-- Table structure for table `pma__relation`
--

CREATE TABLE `pma__relation` (
  `master_db` varchar(64) NOT NULL DEFAULT '',
  `master_table` varchar(64) NOT NULL DEFAULT '',
  `master_field` varchar(64) NOT NULL DEFAULT '',
  `foreign_db` varchar(64) NOT NULL DEFAULT '',
  `foreign_table` varchar(64) NOT NULL DEFAULT '',
  `foreign_field` varchar(64) NOT NULL DEFAULT ''
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Relation table';

-- --------------------------------------------------------

--
-- Table structure for table `pma__savedsearches`
--

CREATE TABLE `pma__savedsearches` (
  `id` int(5) UNSIGNED NOT NULL,
  `username` varchar(64) NOT NULL DEFAULT '',
  `db_name` varchar(64) NOT NULL DEFAULT '',
  `search_name` varchar(64) NOT NULL DEFAULT '',
  `search_data` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Saved searches';

-- --------------------------------------------------------

--
-- Table structure for table `pma__table_coords`
--

CREATE TABLE `pma__table_coords` (
  `db_name` varchar(64) NOT NULL DEFAULT '',
  `table_name` varchar(64) NOT NULL DEFAULT '',
  `pdf_page_number` int(11) NOT NULL DEFAULT 0,
  `x` float UNSIGNED NOT NULL DEFAULT 0,
  `y` float UNSIGNED NOT NULL DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Table coordinates for phpMyAdmin PDF output';

-- --------------------------------------------------------

--
-- Table structure for table `pma__table_info`
--

CREATE TABLE `pma__table_info` (
  `db_name` varchar(64) NOT NULL DEFAULT '',
  `table_name` varchar(64) NOT NULL DEFAULT '',
  `display_field` varchar(64) NOT NULL DEFAULT ''
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Table information for phpMyAdmin';

-- --------------------------------------------------------

--
-- Table structure for table `pma__table_uiprefs`
--

CREATE TABLE `pma__table_uiprefs` (
  `username` varchar(64) NOT NULL,
  `db_name` varchar(64) NOT NULL,
  `table_name` varchar(64) NOT NULL,
  `prefs` text NOT NULL,
  `last_update` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Tables'' UI preferences';

-- --------------------------------------------------------

--
-- Table structure for table `pma__tracking`
--

CREATE TABLE `pma__tracking` (
  `db_name` varchar(64) NOT NULL,
  `table_name` varchar(64) NOT NULL,
  `version` int(10) UNSIGNED NOT NULL,
  `date_created` datetime NOT NULL,
  `date_updated` datetime NOT NULL,
  `schema_snapshot` text NOT NULL,
  `schema_sql` text DEFAULT NULL,
  `data_sql` longtext DEFAULT NULL,
  `tracking` set('UPDATE','REPLACE','INSERT','DELETE','TRUNCATE','CREATE DATABASE','ALTER DATABASE','DROP DATABASE','CREATE TABLE','ALTER TABLE','RENAME TABLE','DROP TABLE','CREATE INDEX','DROP INDEX','CREATE VIEW','ALTER VIEW','DROP VIEW') DEFAULT NULL,
  `tracking_active` int(1) UNSIGNED NOT NULL DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Database changes tracking for phpMyAdmin';

-- --------------------------------------------------------

--
-- Table structure for table `pma__userconfig`
--

CREATE TABLE `pma__userconfig` (
  `username` varchar(64) NOT NULL,
  `timevalue` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `config_data` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='User preferences storage for phpMyAdmin';

--
-- Dumping data for table `pma__userconfig`
--

INSERT INTO `pma__userconfig` (`username`, `timevalue`, `config_data`) VALUES
('root', '2025-10-16 15:37:14', '{\"Console\\/Mode\":\"show\",\"Console\\/Height\":-52.008417}');

-- --------------------------------------------------------

--
-- Table structure for table `pma__usergroups`
--

CREATE TABLE `pma__usergroups` (
  `usergroup` varchar(64) NOT NULL,
  `tab` varchar(64) NOT NULL,
  `allowed` enum('Y','N') NOT NULL DEFAULT 'N'
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='User groups with configured menu items';

-- --------------------------------------------------------

--
-- Table structure for table `pma__users`
--

CREATE TABLE `pma__users` (
  `username` varchar(64) NOT NULL,
  `usergroup` varchar(64) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin COMMENT='Users and their assignments to user groups';

--
-- Indexes for dumped tables
--

--
-- Indexes for table `pma__bookmark`
--
ALTER TABLE `pma__bookmark`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `pma__central_columns`
--
ALTER TABLE `pma__central_columns`
  ADD PRIMARY KEY (`db_name`,`col_name`);

--
-- Indexes for table `pma__column_info`
--
ALTER TABLE `pma__column_info`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `db_name` (`db_name`,`table_name`,`column_name`);

--
-- Indexes for table `pma__designer_settings`
--
ALTER TABLE `pma__designer_settings`
  ADD PRIMARY KEY (`username`);

--
-- Indexes for table `pma__export_templates`
--
ALTER TABLE `pma__export_templates`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `u_user_type_template` (`username`,`export_type`,`template_name`);

--
-- Indexes for table `pma__favorite`
--
ALTER TABLE `pma__favorite`
  ADD PRIMARY KEY (`username`);

--
-- Indexes for table `pma__history`
--
ALTER TABLE `pma__history`
  ADD PRIMARY KEY (`id`),
  ADD KEY `username` (`username`,`db`,`table`,`timevalue`);

--
-- Indexes for table `pma__navigationhiding`
--
ALTER TABLE `pma__navigationhiding`
  ADD PRIMARY KEY (`username`,`item_name`,`item_type`,`db_name`,`table_name`);

--
-- Indexes for table `pma__pdf_pages`
--
ALTER TABLE `pma__pdf_pages`
  ADD PRIMARY KEY (`page_nr`),
  ADD KEY `db_name` (`db_name`);

--
-- Indexes for table `pma__recent`
--
ALTER TABLE `pma__recent`
  ADD PRIMARY KEY (`username`);

--
-- Indexes for table `pma__relation`
--
ALTER TABLE `pma__relation`
  ADD PRIMARY KEY (`master_db`,`master_table`,`master_field`),
  ADD KEY `foreign_field` (`foreign_db`,`foreign_table`);

--
-- Indexes for table `pma__savedsearches`
--
ALTER TABLE `pma__savedsearches`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `u_savedsearches_username_dbname` (`username`,`db_name`,`search_name`);

--
-- Indexes for table `pma__table_coords`
--
ALTER TABLE `pma__table_coords`
  ADD PRIMARY KEY (`db_name`,`table_name`,`pdf_page_number`);

--
-- Indexes for table `pma__table_info`
--
ALTER TABLE `pma__table_info`
  ADD PRIMARY KEY (`db_name`,`table_name`);

--
-- Indexes for table `pma__table_uiprefs`
--
ALTER TABLE `pma__table_uiprefs`
  ADD PRIMARY KEY (`username`,`db_name`,`table_name`);

--
-- Indexes for table `pma__tracking`
--
ALTER TABLE `pma__tracking`
  ADD PRIMARY KEY (`db_name`,`table_name`,`version`);

--
-- Indexes for table `pma__userconfig`
--
ALTER TABLE `pma__userconfig`
  ADD PRIMARY KEY (`username`);

--
-- Indexes for table `pma__usergroups`
--
ALTER TABLE `pma__usergroups`
  ADD PRIMARY KEY (`usergroup`,`tab`,`allowed`);

--
-- Indexes for table `pma__users`
--
ALTER TABLE `pma__users`
  ADD PRIMARY KEY (`username`,`usergroup`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `pma__bookmark`
--
ALTER TABLE `pma__bookmark`
  MODIFY `id` int(10) UNSIGNED NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `pma__column_info`
--
ALTER TABLE `pma__column_info`
  MODIFY `id` int(5) UNSIGNED NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `pma__export_templates`
--
ALTER TABLE `pma__export_templates`
  MODIFY `id` int(5) UNSIGNED NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `pma__history`
--
ALTER TABLE `pma__history`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `pma__pdf_pages`
--
ALTER TABLE `pma__pdf_pages`
  MODIFY `page_nr` int(10) UNSIGNED NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `pma__savedsearches`
--
ALTER TABLE `pma__savedsearches`
  MODIFY `id` int(5) UNSIGNED NOT NULL AUTO_INCREMENT;
--
-- Database: `test`
--
CREATE DATABASE IF NOT EXISTS `test` DEFAULT CHARACTER SET latin1 COLLATE latin1_swedish_ci;
USE `test`;
--
-- Database: `viosense`
--
CREATE DATABASE IF NOT EXISTS `viosense` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE `viosense`;

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(50) DEFAULT NULL,
  `name` varchar(100) DEFAULT NULL,
  `plate` varchar(20) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `violations`
--

CREATE TABLE `violations` (
  `id` int(11) NOT NULL,
  `name` varchar(100) DEFAULT NULL,
  `plate` varchar(20) DEFAULT NULL,
  `date` date DEFAULT NULL,
  `violation` varchar(255) DEFAULT NULL,
  `fine` decimal(10,2) DEFAULT NULL,
  `model` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `violations`
--
ALTER TABLE `violations`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `violations`
--
ALTER TABLE `violations`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
