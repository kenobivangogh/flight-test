% Uçuş verilerini yükleme
data = load('UCUS_VERI_1.mat');  % UCUS_VERI_1.mat dosyasını yükler
datarota = load('ROTA_1.mat'); % ROTA.mat dosyasını yükler

%% Verilerin ayrıştırılması

dataFields = {'IYRS', 'IMU', 'HVHZ', 'HUCAC', 'GPS', 'AEGRT', 'PIDD'};
tableFields = {'IYRS_tablo', 'IMU_tablo', 'HVHZ_tablo', 'HUCAC_tablo', 'GPS_tablo', 'AEGTR_tablo', 'PIDD_tablo'};
systemTimes = cell(size(dataFields)); % Sistem zamanlarını saklayacak hücre dizisi
time_in_seconds = struct();
for i = 1:numel(dataFields)
   
    finalTable = processDataField(data, dataFields{i}, tableFields{i});  % Veriyi işler
    systemTimeVarName = ['SistemZamani_' dataFields{i}]; % Sistem zamanı değişkenini isimlendir ve kaydet
    systemTimes{i} = finalTable.SistemZamani;
    timeInSecondsField = ['time_in_seconds_' dataFields{i}];
    finalTable.(timeInSecondsField) = finalTable.SistemZamani * 1e-6; %mikrosaniyeden saniyeye çevirme
    assignin('base', systemTimeVarName, systemTimes{i});
    assignin('base', timeInSecondsField, finalTable.(timeInSecondsField));
end

%% IYRS Grubu grafikleri

figure;
plot(time_in_seconds_IYRS, Yatis, 'r-', ...
    time_in_seconds_IYRS, Dikilme, 'g-', ...
    time_in_seconds_IYRS, Yonelme, 'b-', 'LineWidth', 1.5);
xlabel('Zaman (saniye)');
ylabel('Açı (derece)');
title('Yatış, Dikilme ve Yönelme Açıları - Zaman Grafiği');
legend('Yatış', 'Dikilme', 'Yönelme');
grid on;

figure;
plot(time_in_seconds_IYRS, Irtifa, 'LineWidth', 2);
xlabel('Zaman (s)', 'FontSize', 12);
ylabel('İrtifa (m)', 'FontSize', 12);
title('Zaman İçinde Uçuş Yüksekliği Değişimi', 'FontSize', 14);
grid on;

figure;
subplot(1,2,1);
plot(Boylam, Enlem, 'k-', 'LineWidth', 1.5);
xlabel('Boylam (derece)');
ylabel('Enlem (derece)');
title('2D Uçuş Rotası');
grid on;

subplot(1,2,2);
plot3(Boylam, Enlem, Irtifa, 'm-', 'LineWidth', 2);
xlabel('Boylam (Longitude)', 'FontSize', 12);
ylabel('Enlem (Latitude)', 'FontSize', 12);
zlabel('Yükseklik (m)', 'FontSize', 12);
title('3D Uçuş Rotası', 'FontSize', 14);
grid on;
rotate3d on;

%% IMU Grubu Grafikleri

figure;
plot(time_in_seconds_IMU, GyrX, 'g', ...
     time_in_seconds_IMU, GyrY, 'r', ...
     time_in_seconds_IMU, GyrZ, 'b');
xlabel('Zaman (saniye)');
ylabel('Açısal Hız (rad/s)');
title('Açısal Hızların Karşılaştırmalı Grafiği');
legend('Yatış (p)', 'Dikilme (q)', 'Yönelme (r)');
grid on;

figure;
plot(time_in_seconds_IMU, IvmeX, 'g', ...
     time_in_seconds_IMU, IvmeY, 'b', ...
     time_in_seconds_IMU, IvmeZ, 'r');
xlabel('Zaman (saniye)');
ylabel('İvme (m/s^2)');
title('İvme Eksenlerinin Karşılaştırmalı Grafiği');
legend('X Ekseni', 'Y Ekseni', 'Z Ekseni');
grid on;

figure;
subplot(2,1,1);
plot(time_in_seconds_IMU, GyrX, 'b', time_in_seconds_IMU, GyrY, 'r', time_in_seconds_IMU, GyrZ, 'g');
xlabel('Zaman (saniye)');
ylabel('Açısal Hız (rad/s)');
title('Açısal Hızlar');
legend('Yatış (p)', 'Dikilme (q)', 'Yönelme (r)');
grid on;

subplot(2,1,2);
plot(time_in_seconds_IMU, IvmeX, 'b', time_in_seconds_IMU, IvmeY, 'r', time_in_seconds_IMU, IvmeZ, 'g');
xlabel('Zaman (saniye)');
ylabel('İvme (m/s^2)');
title('İvme');
legend('X Ekseni', 'Y Ekseni', 'Z Ekseni');
grid on;

%% HVHZ Grubu Grafikleri

figure;
plot( time_in_seconds_HVHZ,Havahizi);
xlabel('Zaman (s)', 'FontSize', 12);
ylabel('Hava Hızı (m/s)', 'FontSize', 12);
title('Zaman İçinde Hava Hızı Değişimi', 'FontSize', 14);
grid on;

%% HUCAC Grubu Grafikleri

figure;
plot(time_in_seconds_HUCAC, Hucac, 'b-');
xlabel('Zaman (saniye)');
ylabel('Hücum Açısı (derece)');
title('Hücum Açısı Zaman Grafiği');
grid on;

%% GPS Grubu Grafikleri

figure;
subplot(3,1,1);
plot(time_in_seconds_GPS, YerHizi, 'r-', 'LineWidth', 1.5);
xlabel('Zaman (saniye)');
ylabel('Yer Hızı (m/s)');
title('Yer Hızı Zaman Grafiği');
grid on;

subplot(3,1,2);
plot(time_in_seconds_GPS, DuseyHiz, 'b-', 'LineWidth', 1.5);
xlabel('Zaman (saniye)');
ylabel('Düşey Hız (m/s)');
title('Düşey Hız Zaman Grafiği');
grid on;

subplot(3,1,3);
plot(time_in_seconds_GPS, Yerizi, 'g-', 'LineWidth', 1.5);
xlabel('Zaman (saniye)');
ylabel('Yer İzi (derece)');
title('Yer İzi Zaman Grafiği');
grid on;

%% AEGTR Grubu Grafikleri

figure;
plot(time_in_seconds_AEGRT, Aileron, 'b', ...
    time_in_seconds_AEGRT, Elevator, 'g', ...
    time_in_seconds_AEGRT, Rudder, 'm', ...
    time_in_seconds_AEGRT, TekerDumen, 'r');
xlabel('Zaman (saniye)');
ylabel('Açı (derece)');
title('Kontrol Yüzeyleri Açı - Zaman Grafiği');
legend('Aileron', 'Elevator', 'Rudder', 'TekerDumen')
grid on;

figure;
plot(time_in_seconds_AEGRT, Gaz, 'b');
xlabel('Zaman (saniye)');
ylabel('Gaz (%)');
title('Gaz - Zaman Grafiği');
grid on;

%% PIDD Grubu Grafikleri

figure;
subplot(2,1,1);
plot(time_in_seconds_PIDD, Hedef, 'r-', 'LineWidth', 1.5);
xlabel('Zaman (saniye)');
ylabel('Hedef (derece/saniye)');
title('Hedef Dikilme Hızı Zaman Grafiği');
grid on;

subplot(2,1,2);
plot(time_in_seconds_PIDD, P, 'g-', ...
    time_in_seconds_PIDD, I, 'b-', ...
    time_in_seconds_PIDD, D, 'm-');
xlabel('Zaman (saniye)');
ylabel('Dikilme Kontrolcüsü Değeri');
title('Dikilme Kontrolcüsü PID - Zaman Grafiği');
legend('Proportional (P) Değeri', 'Integral (I) Değeri', 'Derivative (D) Değeri')
grid on;

%% PIDY Grubundaki verilerin ayrıştırılması ve Grafikleri
% PIDD grubu ile karışmaması için;

final_PIDY = createTableFromStruct(data, 'PIDY', 'PIDY_tablo');
SistemZamani_PIDY = final_PIDY.SistemZamani;
Hedef1 = final_PIDY.Hedef;
P1 = final_PIDY.P;
I1 = final_PIDY.I;
D1 = final_PIDY.D;

time_in_seconds_PIDY = SistemZamani_PIDY * 1e-6;

figure;
subplot(2,1,1);
plot(time_in_seconds_PIDY, Hedef1, 'r-', 'LineWidth', 1.5);
xlabel('Zaman (saniye)');
ylabel('Hedef (derece/saniye)');
title('Hedef Yatış Hızı Zaman Grafiği');
grid on;

subplot(2,1,2);
plot(time_in_seconds_PIDY, P1, 'g-', ...
    time_in_seconds_PIDY, I1, 'b-', ...
    time_in_seconds_PIDY, D1, 'm-');
xlabel('Zaman (saniye)');
ylabel('Yatış Kontrolcüsü Değeri');
title('Yatış Kontrolcüsü PID - Zaman Grafiği');
legend('Proportional (P) Değeri', 'Integral (I) Değeri', 'Derivative (D) Değeri')
grid on;

%% ROTA

final_ROTA = createTableFromStruct(datarota, 'ROTA', 'ROTA_tablo');

Numara = final_ROTA.Numara;
Rota_Enlem = final_ROTA.Enlem;
Rota_Boylam = final_ROTA.Boylam;
Rota_Irtifa = final_ROTA.Irtifa;
Rota_Yaricap = final_ROTA.Yaricap;
TurSayisi = final_ROTA.TurSayisi;

figure;
subplot(1,2,1);
geoplot(Rota_Enlem, Rota_Boylam, '-o', 'DisplayName', 'Rota Noktaları');
title('2D Uçuş Rotası');
legend;
grid on;

subplot(1,2,2);
plot3(Rota_Boylam, Rota_Enlem, Rota_Irtifa, 'b', 'LineWidth', 1, 'MarkerSize', 5);
xlabel('Boylam (Longitude)');
ylabel('Enlem (Latitude)');
zlabel('Yükseklik (Altitude)');
title('3D Uçuş Rotası');
grid on;
view(3); % 3D görüntü açısı

figure;
plot(0:(length(Rota_Irtifa)-1), Rota_Irtifa, '-o', 'DisplayName', 'İrtifa');
title('Rota Noktalarındaki İrtifa Değişimleri');
xlabel('Rota Nokta Numarası');
ylabel('İrtifa (metre)');
legend;
grid on;

figure;
subplot(2, 1, 1);
scatter(Numara, Rota_Yaricap, 100, TurSayisi, 'filled');
xlabel('Rota Nokta Numarası');
ylabel('Yarıçap (metre)');
title('Rota Nokta Numarasına Göre Yarıçap ve Tur Sayısı');
grid on;

subplot(2, 1, 2); 
bar(Numara, TurSayisi);
xlabel('Rota Nokta Numarası');
ylabel('Tur Sayısı');
title('Rota Nokta Numarasına Göre Tur Sayısı');
grid on;

figure;
scatter3(Numara, Rota_Yaricap, Rota_Irtifa, 100, TurSayisi, 'filled');
xlabel('Rota Nokta Numarası');
ylabel('Yarıçap (metre)');
zlabel('İrtifa (metre)');
title('Rota Noktalarına Göre Yarıçap, İrtifa ve Tur Sayısı');
grid on;

%%
% 1. Temel İstatistiksel Analiz
fprintf('--- Uçuş Verileri İstatistiksel Analizi ---\n');
fprintf('Ortalama İrtifa: %.2f m\n', mean(Irtifa));
fprintf('Maksimum İrtifa: %.2f m\n', max(Irtifa));
fprintf('Minimum İrtifa: %.2f m\n', min(Irtifa));

fprintf('Ortalama Hava Hızı: %.2f m/s\n', mean(Havahizi));
fprintf('Maksimum Hava Hızı: %.2f m/s\n', max(Havahizi));
fprintf('Minimum Hava Hızı: %.2f m/s\n', min(Havahizi));

fprintf('Ortalama Düşey Hız: %.2f m/s\n', mean(DuseyHiz));
fprintf('Maksimum Düşey Hız: %.2f m/s\n', max(DuseyHiz));
fprintf('Minimum Düşey Hız: %.2f m/s\n', min(DuseyHiz));

fprintf('Ortalama Yer Hızı: %.2f m/s\n', mean(YerHizi));
fprintf('Maksimum Yer Hızı: %.2f m/s\n', max(YerHizi));
fprintf('Minimum Yer Hızı: %.2f m/s\n', min(YerHizi));

fprintf('Ortalama Yatış Açısı: %.2f derece\n', mean(Yatis));
fprintf('Maksimum Yatış Açısı: %.2f derece\n', max(Yatis));
fprintf('Minimum Yatış Açısı: %.2f derece\n', min(Yatis));

fprintf('Ortalama Dikilme Açısı: %.2f derece\n', mean(Dikilme));
fprintf('Maksimum Dikilme Açısı: %.2f derece\n', max(Dikilme));
fprintf('Minimum Dikilme Açısı: %.2f derece\n', min(Dikilme));

fprintf('Ortalama Yonelme Açısı: %.2f derece\n', mean(Yonelme));
fprintf('Maksimum Yonelme Açısı: %.2f derece\n', max(Yonelme));
fprintf('Minimum Yonelme Açısı: %.2f derece\n', min(Yonelme));

fprintf('Ortalama Yatış Açısal Hızı: %.2f rad/s\n', mean(GyrX));
fprintf('Maksimum Yatış Açısal Hızı: %.2f rad/s\n', max(GyrX));
fprintf('Minimum Yatış Açısal Hızı: %.2f rad/s\n', min(GyrX));

fprintf('Ortalama Dikilme Açısal Hızı: %.2f rad/s\n', mean(GyrY));
fprintf('Maksimum Dikilme Açısal Hızı: %.2f rad/s\n', max(GyrY));
fprintf('Minimum Dikilme Açısal Hızı: %.2f rad/s\n', min(GyrY));

fprintf('Ortalama Yönelme Açısal Hızı: %.2f rad/s\n', mean(GyrZ));
fprintf('Maksimum Yönelme Açısal Hızı: %.2f rad/s\n', max(GyrZ));
fprintf('Minimum Yönelme Açısal Hızı: %.2f rad/s\n', min(GyrZ));

fprintf('Ortalama İvme (X-ekseni): %.2f m/s^2\n', mean(IvmeX));
fprintf('Maksimum İvme (X-ekseni): %.2f m/s^2\n', max(IvmeX));
fprintf('Minimum İvme (X-ekseni): %.2f m/s^2\n', min(IvmeX));

fprintf('Ortalama İvme (Y-ekseni): %.2f m/s^2\n', mean(IvmeY));
fprintf('Maksimum İvme (Y-ekseni): %.2f m/s^2\n', max(IvmeY));
fprintf('Minimum İvme (Y-ekseni): %.2f m/s^2\n', min(IvmeY));

fprintf('Ortalama İvme (Z-ekseni): %.2f m/s^2\n', mean(IvmeZ));
fprintf('Maksimum İvme (Z-ekseni): %.2f m/s^2\n', max(IvmeZ));
fprintf('Minimum İvme (Z-ekseni): %.2f m/s^2\n', min(IvmeZ));

fprintf('Ortalama Hücum Açısı: %.2f derece\n', mean(Hucac));
fprintf('Maksimum Hücum Açısı: %.2f derece\n', max(Hucac));
fprintf('Minimum Hücum Açısı: %.2f derece\n', min(Hucac));

fprintf('Ortalama Hedef Dikilme Hızı: %.2f derece/saniye\n', mean(Hedef));
fprintf('Maksimum Hedef Dikilme Hızı: %.2f derece/saniye\n', max(Hedef));
fprintf('Minimum Hedef Dikilme Hızı: %.2f derece/saniye\n', min(Hedef));

fprintf('Ortalama Dikilme Kontrolcüsü P Değeri: %.2f \n', mean(P));
fprintf('Maksimum Dikilme Kontrolcüsü P Değeri: %.2f \n', max(P));
fprintf('Minimum Dikilme Kontrolcüsü P Değeri: %.2f \n', min(P));

fprintf('Ortalama Dikilme Kontrolcüsü I Değeri: %.2f \n', mean(I));
fprintf('Maksimum Dikilme Kontrolcüsü I Değeri: %.2f \n', max(I));
fprintf('Minimum Dikilme Kontrolcüsü I Değeri: %.2f \n', min(I));

fprintf('Ortalama Dikilme Kontrolcüsü D Değeri: %.2f \n', mean(D));
fprintf('Maksimum Dikilme Kontrolcüsü D Değeri: %.2f \n', max(D));
fprintf('Minimum Dikilme Kontrolcüsü D Değeri: %.2f \n', min(D));

fprintf('Ortalama Hedef Yatış Hızı: %.2f derece/saniye\n', mean(Hedef1));
fprintf('Maksimum Hedef Yatış Hızı: %.2f derece/saniye\n', max(Hedef1));
fprintf('Minimum Hedef Yatış Hızı: %.2f derece/saniye\n', min(Hedef1));

fprintf('Ortalama Yatış Kontrolcüsü P Değeri: %.2f \n', mean(P1));
fprintf('Maksimum Yatış Kontrolcüsü P Değeri: %.2f \n', max(P1));
fprintf('Minimum Yatış Kontrolcüsü P Değeri: %.2f \n', min(P1));

fprintf('Ortalama Yatış Kontrolcüsü I Değeri: %.2f \n', mean(I1));
fprintf('Maksimum Yatış Kontrolcüsü I Değeri: %.2f \n', max(I1));
fprintf('Minimum Yatış Kontrolcüsü I Değeri: %.2f \n', min(I1));

fprintf('Ortalama Yatış Kontrolcüsü D Değeri: %.2f \n', mean(D1));
fprintf('Maksimum Yatış Kontrolcüsü D Değeri: %.2f \n', max(D1));
fprintf('Minimum Yatış Kontrolcüsü D Değeri: %.2f \n', min(D1));

% Standart sapmalar:

fprintf('Hava hızı değerinin standart sapması: %.2f \n', std(Havahizi))
fprintf('Düşey hız değerinin standart sapması: %.2f \n', std(DuseyHiz))
fprintf('Yer hızı değerinin standart sapması: %.2f \n', std(YerHizi))
fprintf('Yatış açısı değerinin standart sapması: %.2f \n', std(Yatis))
fprintf('Dikilme açısı değerinin standart sapması: %.2f \n', std(Dikilme))
fprintf('Yönelme açısı değerinin standart sapması: %.2f \n', std(Yonelme))
fprintf('Yatış açısal hızı değerinin standart sapması: %.2f \n', std(GyrX))
fprintf('Dikilme açısal hızı değerinin standart sapması: %.2f \n', std(GyrY))
fprintf('Yönelme açısal hızı değerinin standart sapması: %.2f \n', std(GyrZ))
fprintf('İvme-x ekseni değerinin standart sapması: %.2f \n', std(IvmeX))
fprintf('İvme-y ekseni değerinin standart sapması: %.2f \n', std(IvmeY))
fprintf('İvme-z ekseni değerinin standart sapması: %.2f \n', std(IvmeZ));
fprintf('Hücum açısı değerinin standart sapması: %.2f \n', std(Hucac));

% Korelasyon:
fprintf('Aileron ve Yatış Açısı arasındaki korelasyon: %.2f \n', corrcoef(Aileron, Yatis))
fprintf('Elevator ve Dikilme Açısı arasındaki korelasyon: %.2f \n', corrcoef(Elevator, Dikilme))
fprintf('Rudder ve Yönelme Açısı arasındaki korelasyon: %.2f \n', corrcoef(Rudder, Yonelme))
fprintf('Elevator ve Hücum Açısı arasındaki korelasyon: %.2f \n', corrcoef(Elevator, Hucac))

