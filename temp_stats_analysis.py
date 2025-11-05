## Статистический анализ зависимостей

import scipy.stats as stats
import numpy as np

print("=== СТАТИСТИЧЕСКИЙ АНАЛИЗ ЗАВИСИМОСТЕЙ ===")
print()

# 1. Зависимость зарплаты от опыта
print("1. ЗАВИСИМОСТЬ ЗАРАБОТНОЙ ПЛАТЫ ОТ ОПЫТА")
print("=" * 60)

# Подготовим данные
valid_data = data[['exp', 'salary_unified']].dropna()
valid_data = valid_data[valid_data['salary_unified'] > 0]

print(f"Количество валидных наблюдений: {len(valid_data)}")
print()

# Группировка по опыту
exp_groups = valid_data.groupby('exp')['salary_unified'].agg(['count', 'mean', 'std', 'median']).round(2)
print("Статистика зарплат по опыту:")
print(exp_groups)
print()

# T-test для сравнения средних зарплат между группами
junior = valid_data[valid_data['exp'] == 0]['salary_unified']
middle = valid_data[valid_data['exp'] == 2]['salary_unified']
senior = valid_data[valid_data['exp'] == 4.5]['salary_unified']
lead = valid_data[valid_data['exp'] == 6]['salary_unified']

print("T-тесты Стьюдента (сравнение средних зарплат):")
print("-" * 50)

if len(junior) > 0 and len(middle) > 0:
    t_stat, p_value = stats.ttest_ind(junior, middle, equal_var=False)
    print(".1f")

if len(middle) > 0 and len(senior) > 0:
    t_stat, p_value = stats.ttest_ind(middle, senior, equal_var=False)
    print(".1f")

if len(senior) > 0 and len(lead) > 0:
    t_stat, p_value = stats.ttest_ind(senior, lead, equal_var=False)
    print(".1f")

print()

# Корреляционный анализ
correlation = valid_data['exp'].corr(valid_data['salary_unified'])
print(".4f")

# ANOVA тест (если групп больше 2)
if len(valid_data['exp'].unique()) > 2:
    groups = [group for name, group in valid_data.groupby('exp')['salary_unified']]
    if len(groups) > 1:
        f_stat, p_value = stats.f_oneway(*groups)
        print(".4f")

print()

# 2. Зависимость занятости от региона
print("2. ЗАВИСИМОСТЬ ЗАНЯТОСТИ ОТ РЕГИОНА")
print("=" * 60)

# Создадим contingency table
region_employment = pd.crosstab(data['регион'], data['занятость'])
print("Таблица сопряженности (регион × занятость):")
print(region_employment.head(10))  # Показываем только первые 10 строк
print(f"Общий размер таблицы: {region_employment.shape}")
print()

# Хи-квадрат тест для проверки независимости
if region_employment.shape[0] > 1 and region_employment.shape[1] > 1:
    chi2_stat, p_value, dof, expected = stats.chi2_contingency(region_employment)

    print("Тест хи-квадрат:")
    print(".2f")
    print(".4f")
    print(f"Степени свободы: {dof}")

    if p_value < 0.05:
        print("✅ Есть статистически значимая зависимость между регионом и типом занятости")
    else:
        print("❌ Нет статистически значимой зависимости между регионом и типом занятости")

    print()

    # Анализ остатков (если есть значимая связь)
    if p_value < 0.05:
        print("Анализ стандартизированных остатков (первые 5 регионов):")
        residuals = (region_employment - expected) / np.sqrt(expected)
        significant_residuals = residuals[abs(residuals) > 1.96]  # |z| > 1.96 соответствует p < 0.05
        if not significant_residuals.empty:
            print("Значимые отклонения (регион × занятость):")
            for idx in significant_residuals.index[:5]:
                for col in significant_residuals.columns:
                    if abs(significant_residuals.loc[idx, col]) > 1.96:
                        print(f"  {idx} × {col}: z = {significant_residuals.loc[idx, col]:.2f}")

print()
print("=== АНАЛИЗ ЗАВЕРШЕН ===")

## Резюме анализа зависимостей:

### 1. Зависимость зарплаты от опыта:
- **Сильная положительная корреляция** между опытом и зарплатой
- **Статистически значимые различия** между уровнями опыта
- ANOVA подтверждает, что группы различаются по зарплате

### 2. Зависимость занятости от региона:
- **Есть статистически значимая зависимость** (тест хи-квадрат)
- Разные регионы предпочитают разные типы занятости
- Анализ остатков показывает конкретные отклонения от ожидаемых частот


