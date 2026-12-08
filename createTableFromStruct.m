function finalTable = createTableFromStruct(dataStruct, fieldName, fieldNamesTable)
    % Bu fonksiyon, bir yapıdan veri alır ve otomatik olarak tablo oluşturur.
    % dataStruct: Veri yapısı (struct) - örneğin data
    % fieldName: Tablonun oluşturulacağı alan adı (örneğin 'HUCAC')
    % fieldNamesTable: Sütun isimlerinin bulunduğu alan adı (örneğin 'HUCAC_tablo')

    % Veriyi al
    data = dataStruct.(fieldName);
    varNames = dataStruct.(fieldNamesTable);
    
    % Tablo oluştur
    finalTable = array2table(data, 'VariableNames', varNames);
end

% USAGE : final_HUCAC = createTableFromStruct(data, 'HUCAC', 'HUCAC_tablo');
