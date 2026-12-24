extends SceneTree
## 자동 보행 검사: 1) 0.4m 격자로 캡슐이 설 수 있는 곳을 채워 막힌 구석이 없는지, 2) 실제로 경로를 걸어 목표에 닿는지, 3) 기둥·벽을 뚫지 못하는지
const S := 0.4
const FALL := 0.6                                            # 공중에서 이만큼 내려가면 떨어진 것으로 본다(m)
const TOLY := 0.3                                            # 도착 높이가 길에 적힌 높이와 이만큼 넘게 다르면 실패(m)
const X0 := -45.0; const X1 := 181.0; const Z0 := -101.2; const Z1 := 166.0   # 광장부터 JR 동쪽 개찰구 바깥 홀까지(Godot 좌표)
const ROUTE := [Vector3(1.6,0,8.5),Vector3(12.0,0,-0.5),Vector3(20.0,0,0.0),Vector3(33.5,0,0.5),Vector3(39.5,0,8.0),Vector3(44.0,0,8.0),Vector3(44.0,0,14.0),Vector3(38.0,0,17.5),Vector3(35.8,0,26.0),Vector3(38.0,0,17.5),Vector3(45.5,0,20.3),Vector3(50.0,0,20.5),Vector3(53.0,0,8.0),Vector3(64.02,0,5.34),Vector3(67.95,0,0.33),Vector3(68.29,0,-2.63),Vector3(68.81,0,5.77),Vector3(69.66,0,12.72),Vector3(75.18,0,6.00),Vector3(86.84,0,6.59),Vector3(89.41,0,19.38),Vector3(88.20,0,9.45),Vector3(92.68,0,4.87),Vector3(101.40,0,7.84),Vector3(102.61,0,17.60),Vector3(101.28,0,6.85),Vector3(104.84,0,1.38),Vector3(122.80,0,3.22),Vector3(124.32,0,9.08),Vector3(125.68,0,16.97),Vector3(127.84,0,24.77),Vector3(128.81,0,32.71),Vector3(137.74,0,31.62),Vector3(141.38,0,34.20),Vector3(142.71,0,45.12),Vector3(144.12,0,55.02),Vector3(153.79,0,55.85),Vector3(146.00,0,58.01),Vector3(146.88,0,65.26),Vector3(155.31,0,64.15),Vector3(161.07,0,63.45),Vector3(164.72,0,61.17),Vector3(165.21,0,54.46),Vector3(165.64,0,51.39),Vector3(165.21,0,54.46),Vector3(170.02,0,58.41),Vector3(167.91,0,64.21),Vector3(168.06,0,73.76),Vector3(163.16,0,74.86),Vector3(162.57,0,73.32),Vector3(156.81,0,74.02),Vector3(156.18,0,79.54),Vector3(160.26,0,79.95),Vector3(162.90,0,95.04),Vector3(160.88,0,89.24),Vector3(156.95,0,90.02),Vector3(157.30,0,96.23),Vector3(155.43,0,89.91),Vector3(153.97,0,87.06),Vector3(153.06,0,79.62),Vector3(153.97,0,87.06),Vector3(149.84,0,89.58),Vector3(144.59,0,87.80),Vector3(131.37,0,86.79),Vector3(132.10,0,92.75),Vector3(134.46,0,100.52),Vector3(135.27,0,110.50),Vector3(137.07,0,126.90),Vector3(135.99,0,116.45),Vector3(146.91,0,115.12),Vector3(152.24,0,117.49),Vector3(154.05,0,132.38),Vector3(152.24,0,117.49),Vector3(147.69,0,104.95),Vector3(146.96,0,99.00),Vector3(134.30,0,102.56),Vector3(126.92,0,106.48),Vector3(117.73,0,107.09),Vector3(113.32,0,108.14),Vector3(109.60,0,109.60),Vector3(110.80,0,116.00),Vector3(111.65,0,124.80),Vector3(110.80,0,116.00),Vector3(109.60,0,109.60),Vector3(94.00,0,116.00),Vector3(95.90,0,119.60),Vector3(94.00,0,116.00),Vector3(82.50,0,121.00),Vector3(79.30,0,124.50),Vector3(80.00,0,127.00),Vector3(78.50,0,123.00),Vector3(79.20,0,118.60),Vector3(77.00,0,123.00),Vector3(67.40,0,126.50),Vector3(62.10,0,130.00),Vector3(61.40,0,133.40),Vector3(57.50,0,131.00),Vector3(53.50,0,133.50),Vector3(53.50,0,128.00),Vector3(51.00,0,126.00),Vector3(43.50,0,126.60),Vector3(25.00,0,128.50),Vector3(11.50,0,129.80),Vector3(25.00,0,128.50),Vector3(43.50,0,126.60),Vector3(51.00,0,126.00),Vector3(53.50,0,120.50),Vector3(58.00,0,120.00),Vector3(58.00,0,111.70),Vector3(60.60,0,113.60),Vector3(76.40,0,107.30),Vector3(92.60,0,99.20),Vector3(95.50,0,106.60),Vector3(106.30,0,95.90),Vector3(111.50,0,95.30),Vector3(106.00,0,102.40),Vector3(107.50,0,106.20),Vector3(117.73,0,107.09),Vector3(126.60,0,102.99),Vector3(126.14,0,93.48),Vector3(116.22,0,94.69),Vector3(111.45,0,95.27),Vector3(120.57,0,89.12),Vector3(125.47,0,86.30),Vector3(131.37,0,86.79),Vector3(143.62,0,88.12),Vector3(153.97,0,87.06),Vector3(152.64,0,76.14),Vector3(148.21,0,76.18),Vector3(145.37,0,66.95),Vector3(144.16,0,57.03),Vector3(142.71,0,45.12),Vector3(141.38,0,34.20),Vector3(137.74,0,31.62),Vector3(145.64,0,30.25),Vector3(144.72,0,22.71),Vector3(143.78,0,11.74),Vector3(136.83,0,12.59),Vector3(135.81,0,4.15),Vector3(137.61,0,2.42),Vector3(136.96,0,-4.55),Vector3(139.97,0,-7.94),Vector3(145.04,0,-9.37),Vector3(143.97,0,-18.10),Vector3(145.04,0,-9.37),Vector3(144.22,0,-7.78),Vector3(148.99,0,-8.37),Vector3(153.99,0,-8.64),Vector3(152.95,0,-17.18),Vector3(153.99,0,-8.64),Vector3(163.38,0,-9.28),Vector3(162.21,0,-18.91),Vector3(164.55,0,-9.00),Vector3(176.45,0,-10.37),Vector3(165.83,0,-9.30),Vector3(167.10,0,3.86),Vector3(168.26,0,-2.32),Vector3(172.69,0,0.16),Vector3(175.28,0,1.56),Vector3(179.74,0,0.91),Vector3(180.17,0,-2.16),Vector3(174.99,0,-1.63),Vector3(168.79,0,3.66),Vector3(169.30,0,13.67),Vector3(166.31,0,18.06),Vector3(164.34,0,14.27),Vector3(161.18,0,15.66),Vector3(162.28,0,22.99),Vector3(164.87,0,22.77),Vector3(165.86,0,29.20),Vector3(163.67,0,29.47),Vector3(166.20,0,31.17),Vector3(167.36,0,39.09),Vector3(164.45,0,42.47),Vector3(165.48,0,48.39),Vector3(165.40,0,51.92),Vector3(165.18,0,56.68),Vector3(163.66,0,59.08),Vector3(164.21,0,63.65),Vector3(168.24,0,63.66),Vector3(169.42,0,74.10),Vector3(169.34,0,66.05),Vector3(171.31,0,62.38),Vector3(174.69,0,61.97),Vector3(181.61,0,60.93),Vector3(184.49,0,59.77),Vector3(187.53,0,59.10),Vector3(184.86,0,58.62),Vector3(183.39,0,48.22),Vector3(182.60,0,44.28),Vector3(185.14,0,41.96),Vector3(184.24,0,37.03),Vector3(180.86,0,37.44),Vector3(181.13,0,40.43),Vector3(177.25,0,41.71),Vector3(172.68,0,45.49),Vector3(173.29,0,48.84),Vector3(172.15,0,50.29),Vector3(169.93,0,51.07),Vector3(169.48,0,53.94),Vector3(169.76,0,57.94),Vector3(172.54,0,60.92),Vector3(169.52,0,55.95),Vector3(168.31,0,46.03),Vector3(173.58,0,41.35),Vector3(173.41,0,33.32),Vector3(171.22,0,28.55),Vector3(169.69,0,17.65),Vector3(171.17,0,14.95),Vector3(168.56,0,11.74),Vector3(171.26,0,7.39),Vector3(167.10,0,3.86),Vector3(156.62,0,4.64),Vector3(149.60,0,0.76),Vector3(144.14,0,1.42),Vector3(144.21,0,8.67),Vector3(145.47,0,12.34),Vector3(157.38,0,10.89),Vector3(145.47,0,12.34),Vector3(136.83,0,12.59),Vector3(135.81,0,4.15),Vector3(137.61,0,2.42),Vector3(136.49,0,-3.49),Vector3(120.48,0,-2.54),Vector3(94.67,0,0.60),Vector3(74.94,0,4.01),Vector3(64.02,0,5.34),Vector3(57.0,0,5.6),Vector3(53.0,0,5.6),Vector3(53.0,0,8.0),Vector3(50.0,0,20.5),Vector3(45.5,0,20.3),Vector3(39.5,0,2.0),Vector3(38.5,0,-10.0),Vector3(33.0,0,-12.0),Vector3(33.6,0,-23.6),Vector3(29.2,0,-26.2),Vector3(30.80,0,-30.10),Vector3(31.30,0,-33.60),Vector3(31.10,0,-36.20),Vector3(34.60,0,-53.80),Vector3(35.70,0,-60.00),Vector3(33.70,0,-67.50),Vector3(33.70,0,-73.40),Vector3(39.80,0,-74.30),Vector3(40.05,0,-78.80),Vector3(38.00,0,-81.60),Vector3(37.50,0,-85.00),Vector3(38.00,0,-81.60),Vector3(40.05,0,-78.80),Vector3(39.80,0,-74.30),Vector3(33.70,0,-73.60),Vector3(26.10,0,-73.60),Vector3(25.80,0,-81.00),Vector3(25.20,0,-88.80),Vector3(36.00,0,-90.20),Vector3(45.00,0,-91.20),Vector3(56.00,0,-90.50),Vector3(58.50,0,-84.00),Vector3(55.50,0,-78.00),Vector3(48.00,0,-75.20),Vector3(41.50,0,-74.20),Vector3(33.70,0,-73.60),Vector3(26.10,0,-73.60),Vector3(25.80,0,-81.00),Vector3(23.00,0,-85.80),Vector3(14.50,0,-85.00),Vector3(3.00,0,-83.50),Vector3(14.50,0,-85.00),Vector3(23.00,0,-85.80),Vector3(25.80,0,-81.00),Vector3(26.10,0,-73.60),Vector3(26.70,0,-62.00),Vector3(24.40,0,-51.70),Vector3(21.80,0,-38.00),Vector3(27.80,0,-34.30),Vector3(27.40,0,-31.20),Vector3(27.00,0,-26.60),Vector3(28.00,0,-21.00),Vector3(33.0,0,-12.0),Vector3(33.0,0,-2.0),Vector3(26.0,0,2.5),Vector3(23.0,0,5.0),Vector3(23.0,0,13.0),Vector3(26.3,0,16.5),Vector3(25.7,0,21.8),Vector3(26.3,0,16.5),Vector3(22.3,0,14.5),Vector3(20.0,0,30.0),Vector3(18.0,0,50.0),Vector3(21.0,0,82.0),Vector3(20.0,0,95.0),Vector3(26.0,0,100.0),Vector3(35.0,0,100.0),Vector3(34.9,0,105.0),Vector3(30.0,0,110.0),Vector3(34.9,0,105.0),Vector3(35.0,0,100.0),Vector3(36.0,0,75.0),Vector3(30.0,0,51.0),Vector3(18.0,0,42.0),Vector3(10.4,0,30.0),Vector3(12.5,0,14.0),Vector3(12.0,0,-0.5),Vector3(6.8,0,-3.0),Vector3(6.5,0,-10.5),Vector3(6.8,0,-3.0),Vector3(1.0,0,3.2),Vector3(-13.00,0,10.00),Vector3(-13.00,0,22.00),Vector3(-9.50,0,28.00),Vector3(-16.00,0,50.00),Vector3(-16.00,0,56.40),Vector3(-14.50,0,61.50),Vector3(-13.00,0,75.00),Vector3(-12.60,0,90.00),Vector3(-12.55,0,94.60),Vector3(-10.00,0,97.40),Vector3(-21.00,0,98.50),Vector3(-14.33,0,102.74),Vector3(-13.55,0,110.51),Vector3(-15.25,0,110.67),Vector3(-16.04,0,102.71),Vector3(-18.82,0,89.93),Vector3(-20.81,0,70.03),Vector3(-22.30,0,55.10),Vector3(-29.53,0,55.22),Vector3(-32.06,0,61.10),Vector3(-30.07,0,81.00),Vector3(-30.33,0,92.48),Vector3(-33.83,0,92.63),Vector3(-37.53,0,93.81),Vector3(-31.96,0,94.26),Vector3(-31.32,0,100.62),Vector3(-33.01,0,100.79),Vector3(-31.96,0,111.34),Vector3(-30.81,0,122.88),Vector3(-28.21,0,123.73),Vector3(-23.18,0,122.32),Vector3(-23.97,0,114.36),Vector3(-25.71,0,114.53),Vector3(-25.10,0,120.70),Vector3(-25.28,0,123.94),Vector3(-25.10,0,131.76),Vector3(-23.51,0,145.67),Vector3(-21.77,0,163.08),Vector3(-20.27,0,162.93),Vector3(-16.45,0,172.10),Vector3(-12.67,0,183.78),Vector3(-9.53,0,191.00),Vector3(-8.35,0,197.82),Vector3(-9.98,0,202.60),Vector3(-8.79,0,208.51),Vector3(-7.35,0,212.89),Vector3(-7.38,0,216.61),Vector3(-5.80,0,219.77),Vector3(-5.15,0,223.83),Vector3(-3.47,0,226.57),Vector3(-1.82,0,231.94),Vector3(0.21,0,248.31),Vector3(-1.82,0,231.94),Vector3(-3.47,0,226.57),Vector3(-5.15,0,223.83),Vector3(-5.80,0,219.77),Vector3(-7.38,0,216.61),Vector3(-7.35,0,212.89),Vector3(-8.79,0,208.51),Vector3(-9.98,0,202.60),Vector3(-8.35,0,197.82),Vector3(-9.53,0,191.00),Vector3(-12.67,0,183.78),Vector3(-16.45,0,172.10),Vector3(-20.27,0,162.93),Vector3(-23.51,0,145.67),Vector3(-25.10,0,131.76),Vector3(-26.29,0,123.84),Vector3(-28.48,0,101.95),Vector3(-30.37,0,89.07),Vector3(-31.06,0,71.05),Vector3(-32.51,0,55.52),Vector3(-15.60,0,53.83),Vector3(-7.84,0,53.06),Vector3(-6.09,0,70.57),Vector3(-4.50,0,86.49),Vector3(-4.52,0,101.36),Vector3(-3.70,0,109.52),Vector3(-5.39,0,109.69),Vector3(-6.19,0,101.73),Vector3(-5.39,0,109.69),Vector3(-3.70,0,109.52),Vector3(-4.52,0,101.36),Vector3(-1.21,0,100.23),Vector3(0.97,0,122.12),Vector3(1.27,0,134.15),Vector3(1.87,0,144.14),Vector3(3.51,0,160.56),Vector3(4.05,0,168.04),Vector3(4.15,0,178.08),Vector3(5.54,0,193.01),Vector3(7.53,0,205.88),Vector3(9.22,0,216.76),Vector3(9.52,0,219.75),Vector3(10.81,0,225.65),Vector3(13.40,0,231.42),Vector3(13.80,0,235.40),Vector3(13.30,0,240.47),Vector3(13.43,0,244.78),Vector3(16.38,0,244.79),Vector3(15.33,0,234.24),Vector3(14.84,0,230.77),Vector3(13.70,0,228.38),Vector3(8.82,0,227.86),Vector3(1.86,0,228.55),Vector3(-2.82,0,230.03),Vector3(-2.47,0,233.51),Vector3(-2.87,0,229.53),Vector3(1.88,0,228.75),Vector3(8.86,0,228.26),Vector3(13.96,0,230.96),Vector3(17.44,0,230.61),Vector3(16.88,0,225.04),Vector3(17.44,0,230.61),Vector3(14.85,0,230.87),Vector3(15.33,0,234.24),Vector3(16.38,0,244.79),Vector3(15.09,0,248.33),Vector3(15.98,0,255.28),Vector3(16.64,0,261.85),Vector3(15.78,0,255.30),Vector3(13.80,0,247.46),Vector3(13.43,0,244.78),Vector3(13.30,0,240.47),Vector3(13.80,0,235.40),Vector3(13.30,0,229.42),Vector3(13.35,0,222.88),Vector3(13.10,0,218.39),Vector3(12.21,0,211.44),Vector3(11.11,0,201.50),Vector3(9.72,0,187.57),Vector3(8.23,0,177.67),Vector3(8.63,0,171.60),Vector3(3.51,0,160.56),Vector3(1.87,0,144.14),Vector3(1.27,0,134.15),Vector3(-1.12,0,123.33),Vector3(-2.65,0,120.07),Vector3(-3.42,0,112.31),Vector3(-5.12,0,112.48),Vector3(-4.32,0,120.44),Vector3(-12.46,0,121.45),Vector3(-13.28,0,113.29),Vector3(-14.97,0,113.46),Vector3(-14.17,0,121.42),Vector3(-14.75,0,129.72),Vector3(-13.26,0,144.64),Vector3(-12.31,0,149.07),Vector3(-9.40,0,153.10),Vector3(-8.78,0,160.28),Vector3(-7.89,0,165.21),Vector3(-6.64,0,169.11),Vector3(-5.90,0,176.07),Vector3(-4.71,0,183.99),Vector3(-3.16,0,190.87),Vector3(-1.67,0,197.55),Vector3(-0.68,0,201.17),Vector3(0.79,0,202.83),Vector3(1.66,0,210.99),Vector3(2.85,0,218.40),Vector3(5.84,0,238.20),Vector3(8.87,0,258.50),Vector3(5.84,0,238.20),Vector3(2.85,0,218.40),Vector3(1.66,0,210.99),Vector3(0.79,0,202.83),Vector3(-0.68,0,201.17),Vector3(-1.67,0,197.55),Vector3(-3.16,0,190.87),Vector3(-4.71,0,183.99),Vector3(-5.90,0,176.07),Vector3(-6.64,0,169.11),Vector3(-7.89,0,165.21),Vector3(-8.78,0,160.28),Vector3(-9.40,0,153.10),Vector3(-12.31,0,149.07),Vector3(-13.26,0,144.64),Vector3(-14.75,0,129.72),Vector3(-14.17,0,121.42),Vector3(-14.97,0,113.46),Vector3(-13.28,0,113.29),Vector3(-12.46,0,121.45),Vector3(-12.06,0,123.42),Vector3(-18.23,0,124.04),Vector3(-19.62,0,112.12),Vector3(-20.58,0,102.57),Vector3(-25.06,0,103.42),Vector3(-24.25,0,111.57),Vector3(-25.99,0,111.75),Vector3(-26.79,0,103.79),Vector3(-25.99,0,111.75),Vector3(-24.25,0,111.57),Vector3(-25.06,0,103.42),Vector3(-20.38,0,102.55),Vector3(-20.40,0,102.10),Vector3(-18.50,0,121.60),Vector3(-18.90,0,127.00),Vector3(-18.70,0,132.50),Vector3(-18.00,0,146.20),Vector3(-6.50,0,146.20),Vector3(-9.60,0,138.30),Vector3(-7.60,0,135.50),Vector3(-4.00,0,132.50),Vector3(4.20,0,130.60),Vector3(13.00,0,129.70),Vector3(31.00,0,127.90),Vector3(49.00,0,126.10),Vector3(31.00,0,127.90),Vector3(13.00,0,129.70),Vector3(4.20,0,130.60),Vector3(-4.00,0,132.20),Vector3(-7.80,0,131.00),Vector3(-8.20,0,126.00),Vector3(1.00,0,123.50),Vector3(2.50,0,118.00),Vector3(0.80,0,100.00),Vector3(-1.50,0,97.50),Vector3(-0.20,0,100.00),Vector3(2.50,0,118.00),Vector3(1.00,0,123.50),Vector3(-8.20,0,125.00),Vector3(-17.00,0,124.00),Vector3(-20.00,0,124.80),Vector3(-29.50,0,123.20),Vector3(-33.30,0,121.50),Vector3(-33.50,0,116.00),Vector3(-34.20,0,106.00),Vector3(-30.50,0,101.50),Vector3(-30.00,0,103.00),Vector3(-21.00,0,98.50),Vector3(-10.00,0,97.40),Vector3(-12.55,0,94.60),Vector3(-12.60,0,90.00),Vector3(-20.00,0,90.50),Vector3(-29.00,0,93.00),Vector3(-21.00,0,91.50),Vector3(-21.50,0,78.00),Vector3(-21.50,0,71.00),Vector3(-26.50,0,70.00),Vector3(-25.50,0,65.50),Vector3(-28.30,0,63.70),Vector3(-30.50,0,63.30),Vector3(-39.30,0,67.10),Vector3(-42.20,0,66.50),Vector3(-42.00,0,59.00),Vector3(-33.00,0,60.40),Vector3(-26.50,0,60.50),Vector3(-22.90,0,59.60),Vector3(-21.50,0,62.80),Vector3(-13.00,0,61.50),Vector3(-10.60,0,63.30),Vector3(-4.00,0,57.00),Vector3(2.00,0,53.00),Vector3(2.00,0,47.00),Vector3(2.00,0,44.00),Vector3(2.40,0,39.60),Vector3(3.00,0,35.50),Vector3(-2.00,0,36.70),Vector3(-8.00,0,33.00),Vector3(-9.50,0,28.00),Vector3(-13.00,0,22.00),Vector3(-13.00,0,10.00),Vector3(-6.0,0,2.0),Vector3(-6.0,0,-3.5),Vector3(-1.0,0,-3.5),Vector3(5.0,0,-2.0),Vector3(3.0,0,-9.0),Vector3(0.45,0,-8.6),Vector3(1.0,0,-13.2)]
var fail := 0
var w:PlazaWorld
func check(ok:bool,msg:String)->void:
	print(("PASS " if ok else "FAIL ")+msg); if not ok: fail+=1
func _initialize()->void: run.call_deferred()
## 한 구역을 0.4m 격자로 채워 보기. 겹친 층은 구역마다 따로 부른다. 높이가 0.5m 넘게 차이 나는 이웃 칸은 이어진 것으로 보지 않는다
func grid(nm:String,inf:Dictionary,from:Vector2,more:Array,p:PlazaPlayer,sp:PhysicsDirectSpaceState3D,q:PhysicsShapeQueryParameters3D)->void:
	var open := {}; var nofloor := 0
	var ol := PackedVector2Array(); for v in inf.outline: ol.append(Vector2(v[0],v[1]))
	var bb := Rect2(ol[0],Vector2.ZERO); for v in ol: bb=bb.expand(v)
	var X0 := X0; var X1 := X1; var Z0 := Z0; var Z1 := Z1
	if inf.get('zone')!=null: X0=floorf(bb.position.x)-1.0; X1=bb.end.x+1.0; Z0=floorf(bb.position.y)-1.0; Z1=bb.end.y+1.0      # 따로 만든 구역은 그 외곽만 본다
	if bb.end.y>Z1: Z1=bb.end.y+1.0                            # 게이오 승강장 남쪽처럼 기본 범위 밖으로 나간 곳
	var rs := []; for r in inf.get('raised',[]):
		var pg := PackedVector2Array(); for v in r.poly: pg.append(Vector2(v[0],v[1]))
		rs.append([float(r.z),r.slope,pg,float(r.get('top',1.6))])      # top: 바닥보다 1.6m 넘게 올라가는 계단에서 바닥을 찾기 시작할 높이
	for i in int((X1-X0)/S)+1:
		for j in int((Z1-Z0)/S)+1:
			var c := Vector3(X0+i*S,1.02,Z0+j*S)
			var up := func(h:float)->float: return h+w.lift(Vector3(c.x,h,c.z))      # 지은 높이 -> 실제 높이
			var fy:float=up.call(0.0); c.y=fy+1.02
			for r in rs:                                          # 바닥이 높은 구역과 경사·계단: 그 자리의 바닥 높이에서 검사
				if Geometry2D.is_point_in_polygon(Vector2(c.x,c.z),r[2]):
					var rz:float=up.call(r[0]); c.y=1.02+rz; fy=rz
					if r[1]:
						var rq := PhysicsRayQueryParameters3D.create(Vector3(c.x,rz+r[3],c.z),Vector3(c.x,rz-(5.0 if inf.get('zone')==null else 12.0),c.z)); rq.exclude=[p.get_rid()]; var hit := sp.intersect_ray(rq); fy=hit.position.y if hit else rz; c.y=fy+1.10
			q.transform=Transform3D(Basis(),c)
			var inside := not bb.has_point(Vector2(c.x,c.z)) or not Geometry2D.is_point_in_polygon(Vector2(c.x,c.z),ol) or not Geometry2D.is_point_in_polygon(Vector2(c.x+0.013,c.z+0.017),ol)   # 속이 빈 기둥 안쪽은 제외. 꼭짓점과 줄이 맞는 점은 판정이 틀릴 때가 있어 옆 점도 함께 본다
			for k in inf.columns: inside = inside or Vector2(k[0]-c.x,k[1]-c.z).length()<k[2]
			for g in inf.solids:                               # 실내지도의 벽 덩어리 속도 제외
				var pg := PackedVector2Array(); for v in g: pg.append(Vector2(v[0],v[1]))
				inside = inside or Geometry2D.is_point_in_polygon(Vector2(c.x,c.z),pg)
			if not inside and sp.intersect_shape(q,1).is_empty():
				var r := PhysicsRayQueryParameters3D.create(c+Vector3(0.013,0,0.017),c+Vector3(0.013,-1.6,0.017)); r.exclude=[p.get_rid()]
				if sp.intersect_ray(r).is_empty(): nofloor+=1; print('떨어진 바닥 ',c)
				open[Vector2i(i,j)]=fy
	var st := Vector2i(roundi((from.x-X0)/S),roundi((from.y-Z0)/S)); var seen := {st:true}; var todo := [st]
	for m in more:                                             # 개찰기 사이가 격자보다 좁아 끊긴 곳. 지나갈 수 있는지는 아래 걷기에서 확인
		var b := Vector2i(roundi((m.x-X0)/S),roundi((m.y-Z0)/S)); seen[b]=true; todo.append(b)
	while todo.size()>0:
		var a:Vector2i=todo.pop_back()
		for d in [Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
			if open.has(a+d) and not seen.has(a+d) and absf(open[a+d]-open[a])<0.5: seen[a+d]=true; todo.append(a+d)
	var lost := []
	for k in open: if not seen.has(k): lost.append([snappedf(X0+k.x*S,0.1),snappedf(Z0+k.y*S,0.1)])
	var rest := {}; var tiny := 0; for k in open: if not seen.has(k): rest[k]=true
	while rest.size()>0:                                       # 떨어진 구석마다 크기와 자리
		var a0:Vector2i=rest.keys()[0]; var td := [a0]; rest.erase(a0); var n0 := 0; var lo:=a0; var hi:=a0
		while td.size()>0:
			var a:Vector2i=td.pop_back(); n0+=1; lo=Vector2i(mini(lo.x,a.x),mini(lo.y,a.y)); hi=Vector2i(maxi(hi.x,a.x),maxi(hi.y,a.y))
			for d in [Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
				if rest.has(a+d): rest.erase(a+d); td.append(a+d)
		if n0<=2 or (n0==3 and lo.x==hi.x): tiny+=n0             # 개찰기 사이처럼 한 줄로만 지나는 틈 포함
		print("떨어진 구석 %d칸 x %.1f~%.1f z %.1f~%.1f"%[n0,X0+lo.x*S,X0+hi.x*S,Z0+lo.y*S,Z0+hi.y*S])
	check(nofloor==0,nm+" "+"바닥 없는 칸 %d / 설 수 있는 칸 %d"%[nofloor,open.size()])
	check(seen.size()+tiny==open.size(),nm+" "+"이어진 칸 %d / %d (격자보다 좁은 틈 %d칸 제외)"%[seen.size(),open.size(),tiny])
func run()->void:
	w=PlazaWorld.new(); root.add_child(w); w.setup(Vector2i(64,64))
	var zo := OS.get_environment('ZONE_ONLY'); var wz := OS.get_environment('WALK_ZONE')       # ZONE_ONLY: 구역 하나만 불러 검사. WALK_ZONE: 전체를 불러 놓고 그 구역만 검사
	if zo!='': wz=zo
	var ROUTE := ROUTE; var zi := {}; var jn := OS.get_environment('WALK_JOIN')      # WALK_JOIN: 전체를 불러 놓고 구역이 만나는 자리만 걷기(tests/joins.json의 이름, 지도 좌표)
	if jn!='': ROUTE=JSON.parse_string(FileAccess.get_file_as_string('res://tests/joins.json'))[jn].map(func(v): return Vector3(v[0]+120.0,v[2],200.0-v[1])); OS.set_environment('WALK_RANGE','0,%d'%(ROUTE.size()-1))
	if wz!='':
		for k in ([w.info]+w.parts): if k.get('zone')!=null and k.zone.name==wz: zi=k
		ROUTE=zi.route.map(func(v): return Vector3(v[0],v[1],v[2]))
	var fx := FileAccess.get_file_as_string('res://tests/walk_fix.json'); var fix:Dictionary=JSON.parse_string(fx) if fx!='' else {'높이':{},'건너뛰기':{}}   # 길에 잘못 적힌 높이를 바로잡은 값. 지점의 가로 자리가 바뀌었으면 쓰지 않는다
	var rn := jn if jn!='' else wz if wz!='' else '본체'; var jump:Array=fix['건너뛰기'].get(rn,[]).map(func(v): return int(v)); ROUTE=ROUTE.duplicate(); var hy := {}; var old := 0
	for k in fix['높이'].get(rn,{}):
		var v=fix['높이'][rn][k]; var i := int(k)
		if i<ROUTE.size() and Vector2(ROUTE[i].x-v[0],ROUTE[i].z-v[1]).length()<0.05: ROUTE[i].y=v[2]; hy[i]=true
		else: old+=1
	if old>0: print('길이 바뀌어 쓰지 않은 높이 %d개. walk_fix.json을 고칠 것'%old)
	ROUTE=ROUTE.map(func(v): return w.lifted(v))      # 길은 지은 높이로 적혀 있다
	var p := PlazaPlayer.new(); p.auto=true; root.add_child(p); p.position=ROUTE[0]+Vector3(0,0.05,0)
	for i in 5: await physics_frame
	var sp := p.get_world_3d().direct_space_state; var sh := CapsuleShape3D.new(); sh.radius=0.25; sh.height=1.5
	var q := PhysicsShapeQueryParameters3D.new(); q.shape=sh; q.exclude=[p.get_rid()]
	var only := OS.get_environment('WALK_ONLY')=='push'; var rg := OS.get_environment('WALK_RANGE').split(',')   # 여러 벌로 나눠 함께 돌릴 때: 'push'는 격자와 기둥만, '0,95'는 그 지점 사이만 걷기
	var ra := 0 if rg.size()<2 else int(rg[0]); var rb := ROUTE.size()-1 if rg.size()<2 else int(rg[1]); p.position=ROUTE[ra]+Vector3(0,0.05,0)
	if ra>0 or wz!='' or jn!='':                                          # 중간에서 시작할 때는 그 자리의 실제 바닥 높이에 세운다
		var fr := PhysicsRayQueryParameters3D.create(ROUTE[ra]+Vector3(0,1.6,0),ROUTE[ra]-Vector3(0,6,0)); fr.exclude=[p.get_rid()]; var fh := sp.intersect_ray(fr); if fh: p.position.y=fh.position.y+0.05
	if rg.size()<2 and wz=='': grid('위층',w.info,Vector2(1.0,3.2),[],p,sp,q)
	if rg.size()<2 and wz!='': grid(wz,zi,Vector2(ROUTE[0].x,ROUTE[0].z),zi.zone.get('seeds',[]).map(func(v): return Vector2(v[0]+120.0,-(v[1]-200.0))),p,sp,q)
	var seeds := [['게이오 승강장',Vector2(-19.82,79.98),[]],['JR 북쪽 통로',Vector2(64.0,5.4),[Vector2(165.7,62.5)]]]
	for k in (mini(w.parts.size(),2) if rg.size()<2 and wz=='' else 0): grid(seeds[k][0],w.parts[k],seeds[k][1],seeds[k][2],p,sp,q)
	for k in (w.parts.size() if rg.size()<2 and wz=='' else 0):          # 같은 파일 안에서 다른 층 위에 겹친 곳(게이오 남쪽 개찰구 홀)
		for e in w.parts[k].get('extra',[]): e.zone={}; grid('게이오 남쪽 홀',e,Vector2(1.86,228.55),[],p,sp,q)
	var steps := 0; var len := 0.0; var trace := OS.get_environment('WALK_TRACE')!=''; var known := wz!='' or jn!=''                 # 본체의 ROUTE에는 높이가 없어(모두 0) walk_fix.json에 적힌 지점만 높이를 보고, 나머지는 떨어졌는지만 본다
	for k in range(ra+1,1 if only else rb+1):
		if k in jump:                                                # 걸어서 갈 수 없는 다른 승강장으로 옮겨 가는 지점
			p.position=ROUTE[k]+Vector3(0,0.05,0); p.velocity=Vector3.ZERO; continue
		var g:Vector3=ROUTE[k]; var wanty := known or hy.has(k); var n := 0; var last := p.position; var top := p.position.y; var drop := 0.0; var at := p.position
		while Vector2(p.position.x-g.x,p.position.z-g.z).length()>0.2 and n<1500 and drop<FALL:
			p.auto_dir=Vector3(g.x-p.position.x,0,g.z-p.position.z).normalized(); await physics_frame; n+=1; len+=p.position.distance_to(last); last=p.position
			if trace and n%5==0 and p.is_on_floor(): print('T %.2f %.2f %.2f'%[p.position.x,p.position.y,p.position.z])
			if p.is_on_floor(): top=p.position.y; at=p.position         # 마지막으로 바닥을 밟은 자리
			else: drop=top-p.position.y
		steps+=n; var why := ''; var stuck := false
		if n>=1500: why=' 막힘'; stuck=true
		elif drop>=FALL: stuck=true; why=' 떨어짐: 마지막으로 밟은 자리 (%.2f, %.2f, %.2f)'%[at.x,at.y,at.z]
		elif wanty and absf(p.position.y-g.y)>TOLY: why=' 높이가 다름: 길 %.2f'%g.y
		check(why=='',"지점 %d 도착 (%.1f, %.2f, %.1f) %.1f초%s"%[k,p.position.x,p.position.y,p.position.z,n/60.0,why])
		if stuck and trace:                                          # 무엇에 걸렸나: 닿은 면의 자리와 방향
			for m in p.get_slide_collision_count(): var kc := p.get_slide_collision(m); print('닿음 ',kc.get_position(),' 면 ',kc.get_normal())
		if stuck:                                                    # 막히거나 떨어졌으면 다음 구간은 제자리에서 다시 시작해, 한 곳의 문제가 뒤의 구간을 가리지 않게 한다
			var y1 := g.y if wanty else top
			var fr := PhysicsRayQueryParameters3D.create(Vector3(g.x,y1+1.0,g.z),Vector3(g.x,y1-3.0,g.z)); fr.exclude=[p.get_rid()]; var fh := sp.intersect_ray(fr)
			p.position=Vector3(g.x,(fh.position.y if fh else y1)+0.05,g.z); p.velocity=Vector3.ZERO
			if not fh: print('바닥 없는 지점 %d'%k)
	if not only and rb==ROUTE.size()-1 and wz=='' and jn=='': check(p.position.y>1.2,"북쪽 계단을 올라감, 높이 %.2f m"%p.position.y)
	if not only: print("걸은 거리 %.1f m"%len)
	if rg.size()>=2: print('실패 ',fail); quit(1 if fail else 0); return
	var thru := 0; var tried := 0
	for inf in ([w.info]+w.parts.slice(0,2) if wz=='' else [zi]):
		var ol := PackedVector2Array(); for v in inf.outline: ol.append(Vector2(v[0],v[1]))
		for c in inf.columns:                                   # 기둥마다 네 방향에서 밀어 보기
			var o := Vector3(c[0],0,c[1])
			var part := false; for k in 8: part = part or not Geometry2D.is_point_in_polygon(Vector2(o.x,o.z)+Vector2.from_angle(k*PI/4)*c[2],ol)   # 구역 끝에 걸친 기둥은 제외
			if part: continue
			o.y=c[3] if c.size()>3 else 0.0
			o=w.lifted(o)
			if (wz=='' and (o.x<X0 or o.x>X1 or o.z<Z0 or o.z>Z1)) or not Geometry2D.is_point_in_polygon(Vector2(o.x,o.z),ol): continue
			for k in 4:
				var d := Vector3(1,0,0).rotated(Vector3.UP,k*PI/2); p.position=o-d*(c[2]+0.8)+Vector3(0,0.05,0)
				q.transform=Transform3D(Basis(),p.position+Vector3(0,0.97,0))
				if not sp.intersect_shape(q,1).is_empty(): continue
				var buried := false                             # 출발점이 속이 빈 벽 덩어리 안이면 실제로 설 수 없는 자리라 제외
				for g in inf.solids:
					var pg := PackedVector2Array(); for v in g: pg.append(Vector2(v[0],v[1]))
					buried = buried or Geometry2D.is_point_in_polygon(Vector2(p.position.x,p.position.z),pg)
				if buried: continue
				var fr := PhysicsRayQueryParameters3D.create(p.position+Vector3(0,0.5,0),p.position-Vector3(0,0.6,0)); fr.exclude=[p.get_rid()]
				if sp.intersect_ray(fr).is_empty(): continue          # 발밑에 바닥이 없는 자리(선로 위 등)에서는 밀지 않는다
				p.velocity=Vector3.ZERO; p.auto_dir=d; tried+=1; var mn:=9.0
				for i in 90: await physics_frame; mn=minf(mn,Vector2(p.position.x-o.x,p.position.z-o.z).length())
				if mn<c[2]+0.15: thru+=1; print('뚫린 기둥 ',c,' ',k,' ',mn)
	check(thru==0 and (tried>0 or (wz!='' and zi.columns.size()==0)),"기둥 뚫림 %d / %d회"%[thru,tried])
	var bt := 0; var bh := 0                                  # 네모 기둥과 벽 덩어리: 둘레의 면마다 바깥에서 안쪽으로 밀어 보기
	for inf in (w.parts.slice(1,2) if wz=='' else [zi]):                            # 게이오 승강장의 solids는 벽이 아니라 계단 밑을 격자에서 빼는 표시라 이 검사에 맞지 않음(기둥은 위에서 검사)
		var oo := PackedVector2Array(); for v in inf.outline: oo.append(Vector2(v[0],v[1]))
		for g in inf.solids:
			var pg := PackedVector2Array(); for v in g: pg.append(Vector2(v[0],v[1]))
			for k in pg.size():
				var a := pg[k]; var b := pg[(k+1)%pg.size()]; if a.distance_to(b)<0.5: continue
				var m := (a+b)/2.0; var nn := (b-a).orthogonal().normalized(); if Geometry2D.is_point_in_polygon(m+nn*0.05,pg): nn=-nn
				var s0 := m+nn*0.75
				if not Geometry2D.is_point_in_polygon(s0,oo): continue
				var skip := false
				for h in inf.solids: 
					var ph := PackedVector2Array(); for v in h: ph.append(Vector2(v[0],v[1]))
					skip = skip or Geometry2D.is_point_in_polygon(s0,ph)
				if skip: continue
				var y0 := 0.0; for r in inf.get('raised',[]): 
					var pr := PackedVector2Array(); for v in r.poly: pr.append(Vector2(v[0],v[1]))
					if not r.slope and Geometry2D.is_point_in_polygon(s0,pr): y0=r.z
				y0+=w.lift(Vector3(s0.x,y0,s0.y)); p.position=Vector3(s0.x,y0+0.05,s0.y); q.transform=Transform3D(Basis(),p.position+Vector3(0,0.97,0))
				if not sp.intersect_shape(q,1).is_empty(): continue
				p.velocity=Vector3.ZERO; p.auto_dir=Vector3(-nn.x,0,-nn.y); bt+=1; var hit := false
				for i in 60: await physics_frame; hit = hit or (p.position.y<y0+0.12 and Geometry2D.is_point_in_polygon(Vector2(p.position.x,p.position.z),pg))   # 계단으로 올라선 것은 뚫은 것이 아님
				if hit: bh+=1; print('뚫린 네모 기둥 ',m,' ',p.position)
	check(bh==0 and (bt>0 or wz!=''),"네모 기둥과 벽 덩어리 뚫림 %d / %d면"%[bh,bt])
	print("삼각형 ",w.tri_total," 실패 ",fail); quit(1 if fail else 0)
