mdui.setColorScheme(
    document.documentElement.dataset.primaryColor,
    {
        customColors: [
            {
                name: 'tertiary',
                value: document.documentElement.dataset.secondaryColor,
            },
        ],
    }
);
