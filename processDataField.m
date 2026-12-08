function finalTable = processDataField(data, dataFieldName, tableFieldName)
    % processDataField: Belirli bir veri alanını işler, tabloya çevirir ve değişkenleri atar
    % data: Ana veri yapısı (struct)
    % dataFieldName: İşlenecek veri alanının ismi (string)
    % tableFieldName: İlgili tablo alanının ismi (string)
    % finalTable: İşlenmiş tablo

    % Tabloyu oluştur
    finalTable = createTableFromStruct(data, dataFieldName, tableFieldName);

    % Tablo verilerini otomatik olarak değişkenlere atar, değişkenleri çalışma alanına atar
    assignTableVariables(finalTable);
end

% USAGE : final_GPS = processDataField(data, 'GPS', 'GPS_tablo');
