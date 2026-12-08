function assignTableVariables(tableData)
    % Bu fonksiyon, tablo verilerini otomatik olarak değişkenlere atar.
    % tableData: Girdi tablo verisi (array2table ile oluşturulmuş)

    % Tablodaki her bir sütunu değişken olarak workspace'e atar
    varNames = tableData.Properties.VariableNames;
    for i = 1:numel(varNames)
        assignin('base', varNames{i}, tableData.(varNames{i}));
    end
end

% USAGE : assignTableVariables(final_GPS);
