-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 14-11-2025 a las 21:06:00
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `sistema_ventas`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `admins`
--

CREATE TABLE `admins` (
  `idAdmin` int(11) NOT NULL,
  `nombre` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `admins`
--

INSERT INTO `admins` (`idAdmin`, `nombre`, `password`) VALUES
(1, 'administrador', '0192023a7bbd73250516f069df18b500');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `clientes`
--

CREATE TABLE `clientes` (
  `idCliente` int(11) NOT NULL,
  `nombre` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `telefono` varchar(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `clientes`
--

INSERT INTO `clientes` (`idCliente`, `nombre`, `email`, `telefono`) VALUES
(1, 'benjamin serrano', 'benjaminserrano@gmail.com', '1122736172'),
(2, 'LUQUE MARTIN', 'LQUEUMARTIN@GMAIL.COM', '111242636'),
(3, 'LQUEU MARTIN', 'LUQUEMARITN@GMAIL,COM', '1314616461'),
(4, 'dylan squillarii', 'dylansquillario@gmail.com', '11222736172'),
(5, 'dylan squillario', 'dylansquilalrio@gmail.com', '11222725173'),
(6, 'nicolas perez', 'nicolasperez@gmail.com', '1122747747'),
(7, 'nicolas perez', 'nicolasperez@gmail.com', '114252535'),
(8, 'benjamin serrano1', 'benjaminserrano@gmail.com', '1122736172'),
(9, 'benjamin', 'benjaminserrano@gmail.com', '1122736172');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `detalleventa`
--

CREATE TABLE `detalleventa` (
  `idDetalle` int(11) NOT NULL,
  `idVenta` int(11) DEFAULT NULL,
  `idProducto` int(11) DEFAULT NULL,
  `cantidad` int(11) DEFAULT NULL,
  `subtotal` decimal(10,2) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `factura`
--

CREATE TABLE `factura` (
  `idFactura` int(11) NOT NULL,
  `idVenta` int(11) DEFAULT NULL,
  `fecha` datetime DEFAULT NULL,
  `total` decimal(10,2) DEFAULT NULL,
  `formaPago` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `factura`
--

INSERT INTO `factura` (`idFactura`, `idVenta`, `fecha`, `total`, `formaPago`) VALUES
(1, 1, '2025-11-13 11:59:48', 95000.00, 'Efectivo'),
(2, 3, '2025-11-13 12:29:05', 95000.00, 'Efectivo'),
(3, 5, '2025-11-13 12:35:44', 8000.00, 'Efectivo'),
(4, 7, '2025-11-13 12:45:12', 95000.00, 'Efectivo'),
(5, 9, '2025-11-13 13:05:40', 95000.00, 'Crédito'),
(6, 10, '2025-11-13 13:22:22', 7200.00, 'Efectivo'),
(7, 11, '2025-11-13 13:36:33', 7200.00, 'Débito'),
(8, 12, '2025-11-13 13:45:00', 85500.00, 'Débito'),
(9, 13, '2025-11-13 14:24:53', 25000.00, 'Efectivo'),
(10, 14, '2025-11-13 14:27:02', 25000.00, 'Efectivo'),
(11, 15, '2025-11-13 14:35:23', 25000.00, 'Débito'),
(12, 16, '2025-11-13 14:49:43', 22500.00, 'Efectivo'),
(13, 17, '2025-11-13 14:58:42', 7200.00, 'Efectivo'),
(14, 18, '2025-11-13 15:06:13', 22500.00, 'Efectivo'),
(15, 19, '2025-11-13 15:21:09', 22500.00, 'Débito'),
(16, 20, '2025-11-13 15:25:47', 7200.00, 'Débito'),
(17, 21, '2025-11-13 15:28:56', 22500.00, 'Efectivo'),
(18, 22, '2025-11-13 15:30:06', 22500.00, 'Efectivo'),
(19, 23, '2025-11-13 15:31:05', 14400.00, 'Efectivo'),
(20, 24, '2025-11-14 00:35:56', 2363670.00, 'Efectivo'),
(21, 25, '2025-11-14 00:46:46', 2363670.00, 'Efectivo'),
(22, 26, '2025-11-14 17:00:44', 2363670.00, 'Débito'),
(23, 27, '2025-11-14 17:02:32', 29700.00, 'Débito');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `pago`
--

CREATE TABLE `pago` (
  `idPago` int(11) NOT NULL,
  `idVenta` int(11) DEFAULT NULL,
  `fechaPago` date DEFAULT NULL,
  `monto` decimal(10,2) DEFAULT NULL,
  `metodoPago` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `pedidos_reposicion`
--

CREATE TABLE `pedidos_reposicion` (
  `idPedido` int(11) NOT NULL,
  `idProducto` int(11) NOT NULL,
  `cantidad` int(11) NOT NULL,
  `estado` enum('pendiente','cumplido') DEFAULT 'pendiente',
  `fecha_solicitud` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `pedidos_reposicion`
--

INSERT INTO `pedidos_reposicion` (`idPedido`, `idProducto`, `cantidad`, `estado`, `fecha_solicitud`) VALUES
(1, 3, 5, 'cumplido', '2025-11-13 17:04:55'),
(2, 3, 5, 'cumplido', '2025-11-13 23:08:34');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `productos`
--

CREATE TABLE `productos` (
  `idProducto` int(11) NOT NULL,
  `nombre` varchar(100) DEFAULT NULL,
  `descripcion` text DEFAULT NULL,
  `precio` decimal(10,2) DEFAULT NULL,
  `stock` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `productos`
--

INSERT INTO `productos` (`idProducto`, `nombre`, `descripcion`, `precio`, `stock`) VALUES
(1, 'Teclado gamer', 'Teclado mecánico RGB', 25000.00, 1),
(2, 'Mouse óptico', 'Mouse con cable USB', 8000.00, 12),
(3, 'Monitor 24\"', 'Monitor LED Full HD', 95000.00, 10),
(4, 'Teclado Mecanico Redragon', 'Fizz Pro K616 Wireless RGB 60% Black \\r\\n', 53.95, 5),
(5, 'Placa de Video MSI', 'MSI GeForce RTX 5080 16GB GDDR7 SUPRIM LIQUID SOC', 2626300.00, 0),
(6, 'Placa de Video MSI', 'MSI GeForce RTX 5080 16GB GDDR7 SUPRIM LIQUID SOC', 2500000.00, 3);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `vendedores`
--

CREATE TABLE `vendedores` (
  `idVendedor` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `usuario` varchar(50) NOT NULL,
  `password` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `vendedores`
--

INSERT INTO `vendedores` (`idVendedor`, `nombre`, `usuario`, `password`) VALUES
(1, 'Benjamin Serrano', '', ''),
(2, 'Benjamin Sarmiento', 'benja1208', '1234');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `venta`
--

CREATE TABLE `venta` (
  `idVenta` int(11) NOT NULL,
  `idCliente` int(11) DEFAULT NULL,
  `fecha` datetime DEFAULT NULL,
  `total` decimal(10,2) DEFAULT NULL,
  `idVendedor` int(11) DEFAULT NULL,
  `vendedor` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `venta`
--

INSERT INTO `venta` (`idVenta`, `idCliente`, `fecha`, `total`, `idVendedor`, `vendedor`) VALUES
(1, 1, '2025-11-13 11:59:48', 95000.00, NULL, NULL),
(2, 2, '2025-11-13 12:28:00', 95000.00, NULL, NULL),
(3, 3, '2025-11-13 12:29:05', 95000.00, NULL, NULL),
(4, 4, '2025-11-13 12:34:43', 25000.00, NULL, NULL),
(5, 5, '2025-11-13 12:35:44', 8000.00, NULL, NULL),
(6, 6, '2025-11-13 12:44:10', 95000.00, NULL, NULL),
(7, 7, '2025-11-13 12:45:12', 95000.00, NULL, NULL),
(8, 1, '2025-11-13 13:01:20', 95000.00, NULL, NULL),
(9, 1, '2025-11-13 13:05:40', 95000.00, NULL, NULL),
(10, 1, '2025-11-13 13:22:22', 7200.00, NULL, NULL),
(11, 1, '2025-11-13 13:36:33', 7200.00, 1, NULL),
(12, 1, '2025-11-13 13:45:00', 85500.00, 1, NULL),
(13, 1, '2025-11-13 14:24:53', 25000.00, 1, NULL),
(14, 1, '2025-11-13 14:27:02', 25000.00, 1, NULL),
(15, 1, '2025-11-13 14:35:23', 25000.00, 1, NULL),
(16, 1, '2025-11-13 14:49:43', 22500.00, NULL, 'Benjamin Serrano'),
(17, 1, '2025-11-13 14:58:42', 7200.00, NULL, 'Benjamin Serrano'),
(18, 1, '2025-11-13 15:06:13', 22500.00, NULL, 'Benjamin Serrano'),
(19, 1, '2025-11-13 15:21:09', 22500.00, NULL, 'Benjamin Serrano'),
(20, 1, '2025-11-13 15:25:47', 7200.00, NULL, 'Benjamin Serrano'),
(21, 8, '2025-11-13 15:28:56', 22500.00, NULL, 'Benjamin Serrano'),
(22, 1, '2025-11-13 15:30:06', 22500.00, NULL, 'Benjamin Serrano'),
(23, 1, '2025-11-13 15:31:05', 14400.00, NULL, 'Benjamin Serrano'),
(24, 9, '2025-11-14 00:35:56', 2363670.00, NULL, 'Benjamin Serrano'),
(25, 1, '2025-11-14 00:46:46', 2363670.00, NULL, 'Benjamin Sarmiento'),
(26, 1, '2025-11-14 17:00:44', 2363670.00, NULL, 'Benjamin Sarmiento'),
(27, 1, '2025-11-14 17:02:32', 29700.00, NULL, 'Benjamin Sarmiento');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `admins`
--
ALTER TABLE `admins`
  ADD PRIMARY KEY (`idAdmin`);

--
-- Indices de la tabla `clientes`
--
ALTER TABLE `clientes`
  ADD PRIMARY KEY (`idCliente`);

--
-- Indices de la tabla `detalleventa`
--
ALTER TABLE `detalleventa`
  ADD PRIMARY KEY (`idDetalle`),
  ADD KEY `idVenta` (`idVenta`),
  ADD KEY `idProducto` (`idProducto`);

--
-- Indices de la tabla `factura`
--
ALTER TABLE `factura`
  ADD PRIMARY KEY (`idFactura`),
  ADD KEY `idVenta` (`idVenta`);

--
-- Indices de la tabla `pago`
--
ALTER TABLE `pago`
  ADD PRIMARY KEY (`idPago`),
  ADD KEY `idVenta` (`idVenta`);

--
-- Indices de la tabla `pedidos_reposicion`
--
ALTER TABLE `pedidos_reposicion`
  ADD PRIMARY KEY (`idPedido`),
  ADD KEY `idProducto` (`idProducto`);

--
-- Indices de la tabla `productos`
--
ALTER TABLE `productos`
  ADD PRIMARY KEY (`idProducto`);

--
-- Indices de la tabla `vendedores`
--
ALTER TABLE `vendedores`
  ADD PRIMARY KEY (`idVendedor`);

--
-- Indices de la tabla `venta`
--
ALTER TABLE `venta`
  ADD PRIMARY KEY (`idVenta`),
  ADD KEY `idCliente` (`idCliente`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `admins`
--
ALTER TABLE `admins`
  MODIFY `idAdmin` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT de la tabla `clientes`
--
ALTER TABLE `clientes`
  MODIFY `idCliente` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT de la tabla `detalleventa`
--
ALTER TABLE `detalleventa`
  MODIFY `idDetalle` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `factura`
--
ALTER TABLE `factura`
  MODIFY `idFactura` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=24;

--
-- AUTO_INCREMENT de la tabla `pago`
--
ALTER TABLE `pago`
  MODIFY `idPago` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `pedidos_reposicion`
--
ALTER TABLE `pedidos_reposicion`
  MODIFY `idPedido` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `productos`
--
ALTER TABLE `productos`
  MODIFY `idProducto` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT de la tabla `vendedores`
--
ALTER TABLE `vendedores`
  MODIFY `idVendedor` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `venta`
--
ALTER TABLE `venta`
  MODIFY `idVenta` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=28;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `detalleventa`
--
ALTER TABLE `detalleventa`
  ADD CONSTRAINT `detalleventa_ibfk_1` FOREIGN KEY (`idVenta`) REFERENCES `venta` (`idVenta`),
  ADD CONSTRAINT `detalleventa_ibfk_2` FOREIGN KEY (`idProducto`) REFERENCES `productos` (`idProducto`);

--
-- Filtros para la tabla `factura`
--
ALTER TABLE `factura`
  ADD CONSTRAINT `factura_ibfk_1` FOREIGN KEY (`idVenta`) REFERENCES `venta` (`idVenta`);

--
-- Filtros para la tabla `pago`
--
ALTER TABLE `pago`
  ADD CONSTRAINT `pago_ibfk_1` FOREIGN KEY (`idVenta`) REFERENCES `venta` (`idVenta`);

--
-- Filtros para la tabla `pedidos_reposicion`
--
ALTER TABLE `pedidos_reposicion`
  ADD CONSTRAINT `pedidos_reposicion_ibfk_1` FOREIGN KEY (`idProducto`) REFERENCES `productos` (`idProducto`);

--
-- Filtros para la tabla `venta`
--
ALTER TABLE `venta`
  ADD CONSTRAINT `venta_ibfk_1` FOREIGN KEY (`idCliente`) REFERENCES `clientes` (`idCliente`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
