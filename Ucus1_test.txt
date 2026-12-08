% Uçuş verilerini yükleme
data = load('UCUS_VERI_2.mat');  % UCUS_VERI_1.mat dosyasını yükler
datarota = load('ROTA_2.mat'); % ROTA.mat dosyasını yükler

%% Verilerin ayrıştırılması

dataFields = {'GPS', 'HUCAC', 'HVHZ', 'IYRS'};
tableFields = {'GPS_tablo', 'HUCAC_tablo', 'HVHZ_tablo', 'IYRS_tablo'};
systemTimes = cell(size(dataFields)); % Sistem zamanlarını saklayacak hücre dizisi

for i = 1:numel(dataFields)
    finalTable = processDataField(data, dataFields{i}, tableFields{i});
    systemTimeVarName = ['SistemZamani_' dataFields{i}];
    systemTimes{i} = finalTable.SistemZamani;
    timeInSecondsField = ['time_in_seconds_' dataFields{i}];
    finalTable.(timeInSecondsField) = finalTable.SistemZamani * 1e-6;
    assignin('base', systemTimeVarName, systemTimes{i});
    assignin('base', timeInSecondsField, finalTable.(timeInSecondsField));
end

%% ROTA verilerinin ayrıştırılması ve grafikler

final_ROTA = createTableFromStruct(datarota, 'ROTA', 'ROTA_tablo');

Numara = final_ROTA.Numara;
Rota_Enlem = final_ROTA.Enlem;
Rota_Boylam = final_ROTA.Boylam;
Rota_Irtifa = final_ROTA.Irtifa;
Yaricap = final_ROTA.Yaricap;
TurSayisi = final_ROTA.TurSayisi;

figure;
subplot(1,2,1);
geoplot(Rota_Enlem, Rota_Boylam, '-o', 'DisplayName', 'Rota Noktaları');
title('2D Uçuş Rotası');
legend;
grid on;

for i = 1:length(Rota_Enlem)
    rotaNumarasi = i - 1; % 0'dan başlayarak rota numaralarını belirlemek
    text(Rota_Enlem(i), Rota_Boylam(i), num2str(rotaNumarasi), 'VerticalAlignment', 'bottom', 'HorizontalAlignment', 'right', 'FontSize', 8, 'Color', 'red');
end

subplot(1,2,2);
plot3(Rota_Boylam, Rota_Enlem, Rota_Irtifa, 'b', 'LineWidth', 1, 'MarkerSize', 5);
xlabel('Boylam (Longitude)');
ylabel('Enlem (Latitude)');
zlabel('Yükseklik (Altitude)');
title('3D Uçuş Rotası');
grid on;
view(3); 

for i = 1:length(Rota_Enlem)
    rotaNumarasi = i - 1; 
    text(Rota_Enlem(i), Rota_Boylam(i), num2str(rotaNumarasi), 'VerticalAlignment', 'bottom', 'HorizontalAlignment', 'right', 'FontSize', 8, 'Color', 'red');
end

figure;
plot(0:(length(Rota_Irtifa)-1), Rota_Irtifa, '-o', 'DisplayName', 'İrtifa');
title('Rota Noktalarındaki İrtifa Değişimleri');
xlabel('Rota Nokta Numarası');
ylabel('İrtifa (metre)');
legend;
grid on;

figure;
subplot(2, 1, 1); 
scatter(Numara, Yaricap, 100, TurSayisi, 'filled');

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
scatter3(Numara, Yaricap, Rota_Irtifa, 100, TurSayisi, 'filled');

xlabel('Rota Nokta Numarası');
ylabel('Yarıçap (metre)');
zlabel('İrtifa (metre)');
title('Rota Noktalarına Göre Yarıçap, İrtifa ve Tur Sayısı');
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

%% HUCAC Grubu Grafikleri

figure;
plot(time_in_seconds_HUCAC, Hucac, 'b-');
xlabel('Zaman (saniye)');
ylabel('Hücum Açısı (derece)');
title('Hücum Açısı Zaman Grafiği');
grid on;

%% HVHZ Grubu Grafikleri

time_in_seconds_HVHZ = SistemZamani_HVHZ * 1e-6;

figure;
plot( time_in_seconds_HVHZ,Havahizi);
xlabel('Zaman (s)', 'FontSize', 12);
ylabel('Hava Hızı (m/s)', 'FontSize', 12);
title('Zaman İçinde Hava Hızı Değişimi', 'FontSize', 14);
grid on;

%% IYRS Grubu Grafikleri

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

%%
% % 1. Temel İstatistiksel Analiz
fprintf('--- Uçuş Verileri İstatistiksel Analizi ---\n');
fprintf('Ortalama Hava Hızı: %.2f m/s\n', mean(Havahizi));
fprintf('Maksimum Hava Hızı: %.2f m/s\n', max(Havahizi));
fprintf('Minimum Hava Hızı: %.2f m/s\n', min(Havahizi));

fprintf('Ortalama Düşey Hız: %.2f m/s\n', mean(DuseyHiz));
fprintf('Maksimum Düşey Hız: %.2f m/s\n', max(DuseyHiz));
fprintf('Minimum Düşey Hız: %.2f m/s\n', min(DuseyHiz));

fprintf('Ortalama Yer Hızı: %.2f m/s\n', mean(YerHizi));
fprintf('Maksimum Yer Hızı: %.2f m/s\n', max(YerHizi));
fprintf('Minimum Yer Hızı: %.2f m/s\n', min(YerHizi));

fprintf('Ortalama Hücum Açısı: %.2f derece\n', mean(Hucac));
fprintf('Maksimum Hücum Açısı: %.2f derece\n', max(Hucac));
fprintf('Minimum Hücum Açısı: %.2f derece\n', min(Hucac));

fprintf('Ortalama İrtifa: %.2f m\n', mean(Irtifa));
fprintf('Maksimum İrtifa: %.2f m\n', max(Irtifa));
fprintf('Minimum İrtifa: %.2f m\n', min(Irtifa));

fprintf('Ortalama Yatış Açısı: %.2f derece\n', mean(Yatis));
fprintf('Maksimum Yatış Açısı: %.2f derece\n', max(Yatis));
fprintf('Minimum Yatış Açısı: %.2f derece\n', min(Yatis));

fprintf('Ortalama Dikilme Açısı: %.2f derece\n', mean(Dikilme));
fprintf('Maksimum Dikilme Açısı: %.2f derece\n', max(Dikilme));
fprintf('Minimum Dikilme Açısı: %.2f derece\n', min(Dikilme));

fprintf('Ortalama Yonelme Açısı: %.2f derece\n', mean(Yonelme));
fprintf('Maksimum Yonelme Açısı: %.2f derece\n', max(Yonelme));
fprintf('Minimum Yonelme Açısı: %.2f derece\n', min(Yonelme));

% Standart sapmalar:
fprintf('Hava hızı değerinin standart sapması: %.2f \n', std(Havahizi))
fprintf('Düşey hız değerinin standart sapması: %.2f \n', std(DuseyHiz))
fprintf('Yer hızı değerinin standart sapması: %.2f \n', std(YerHizi))
fprintf('Yatış açısı değerinin standart sapması: %.2f \n', std(Yatis))
fprintf('Dikilme açısı değerinin standart sapması: %.2f \n', std(Dikilme))
fprintf('Yönelme açısı değerinin standart sapması: %.2f \n', std(Yonelme))
fprintf('Hücum açısı değerinin standart sapması: %.2f \n', std(Hucac));